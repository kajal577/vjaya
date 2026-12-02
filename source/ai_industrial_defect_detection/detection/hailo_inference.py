
import logging
from pathlib import Path

import numpy as np


class HailoInference:

    def __init__(self, model_path):

        self.model_path = Path(model_path)

        self.device = None
        self.hef = None
        self.network_group = None
        self.infer_pipeline = None

        self.input_name = None
        self.output_names = []

        self.input_height = 640
        self.input_width = 640

        self.started = False

    def start(self):

        if not self.model_path.exists():

            raise FileNotFoundError(
                f"Hailo model not found: {self.model_path}"
            )

        try:

            from hailo_platform import (
                HEF,
                VDevice,
                ConfigureParams,
                InputVStreamParams,
                OutputVStreamParams,
                InferVStreams,
                FormatType
            )

        except ImportError as error:

            raise RuntimeError(
                "HailoRT Python bindings are not installed."
            ) from error

        try:

            self.hef = HEF(str(self.model_path))

            self.device = VDevice()

            configure_params = ConfigureParams.create_from_hef(
                hef=self.hef,
                interface=None
            )

            network_groups = self.device.configure(
                self.hef,
                configure_params
            )

            self.network_group = network_groups[0]

            input_infos = self.hef.get_input_vstream_infos()

            output_infos = self.hef.get_output_vstream_infos()

            if not input_infos or not output_infos:
                raise RuntimeError(
                    "The HEF model has no input or output streams."
                )

            self.input_name = input_infos[0].name

            self.output_names = [
                info.name for info in output_infos
            ]

            input_shape = input_infos[0].shape

            if len(input_shape) == 3:

                self.input_height = int(input_shape[0])
                self.input_width = int(input_shape[1])

            input_params = InputVStreamParams.make(
                self.hef,
                quantized=False,
                format_type=FormatType.FLOAT32
            )

            output_params = OutputVStreamParams.make(
                self.hef,
                quantized=False,
                format_type=FormatType.FLOAT32
            )

            self.infer_pipeline = InferVStreams(
                self.network_group,
                input_params,
                output_params
            )

            self.network_group_params = (
                self.network_group.create_params()
            )

            self.infer_pipeline.__enter__()

            self.activation_context = (
                self.network_group.activate(
                    self.network_group_params
                )
            )

            self.activation_context.__enter__()

            self.started = True

            logging.info("Hailo inference initialized.")

        except Exception:

            self.stop()

            raise

    def infer(self, image):

        if not self.started:

            raise RuntimeError(
                "Hailo inference has not been started."
            )

        image = np.asarray(
            image,
            dtype=np.float32
        )

        if image.ndim != 3:
            raise ValueError("Input must be a three-dimensional image.")

        if image.shape[:2] != (
            self.input_height,
            self.input_width
        ):

            raise ValueError(
                "Image dimensions do not match the HEF input shape. "
                f"Expected {self.input_width}x{self.input_height}, "
                f"received {image.shape[1]}x{image.shape[0]}."
            )

        if image.shape[2] != 3:
            raise ValueError("Expected a three-channel RGB image.")

        input_data = {
            self.input_name: np.expand_dims(
                image,
                axis=0
            )
        }

        results = self.infer_pipeline.infer(
            input_data
        )

        return {
            name: np.asarray(output)
            for name, output in results.items()
        }

    def stop(self):

        self.started = False

        if getattr(self, "activation_context", None) is not None:

            try:
                self.activation_context.__exit__(
                    None, None, None
                )
            except Exception:
                logging.exception("Hailo activation shutdown error.")

            self.activation_context = None

        if self.infer_pipeline is not None:

            try:
                self.infer_pipeline.__exit__(
                    None, None, None
                )
            except Exception:
                logging.exception("Hailo pipeline shutdown error.")

            self.infer_pipeline = None

        if self.device is not None:

            try:
                self.device.release()
            except Exception:
                logging.exception("Hailo device release error.")

            self.device = None

        self.network_group = None
        self.hef = None

        logging.info("Hailo inference stopped.")
