const roboticsProjects = [
    {
        id: "wifi_scanner",
        name: "ESP32 WIFI SCANNER & SETUP PORTAL",
        platform: "ESP32",
        description: "Scan nearby WiFi networks, view SSID and signal strength on an OLED, and configure WiFi through a phone-friendly setup portal.",
        page: "wifi_scanner.html"
    },

    {
        id: "smart_home_automation",
        name: "SMART HOME AUTOMATION",
        platform: "Arduino",
        description: "Arduino smart home automation project. Project details and source code will be added.",
        page: "smart_home_automation.html"
    },

     {
        id: "self_balancing_robot",
        name: "SELF BALANCING ROBOT",
        platform: "Arduino",
        description: "An Arduino controlled robot project using a gyrosensor module and motor driver to control the car .",
        page: "self_balancing_robot.html"
    },

    {
        id: "maze_solver_car",
        name: "MAZE SOLVER CAR",
        platform: "Arduino",
        description: "Arduino maze-solving robot car project. Project details and source code will be added.",
        page: "maze_solver_car.html"
    },

    {
        id: "security_door_lock",
        name: "SMART SECURITY DOOR LOCK",
        platform: "ESP32",
        description: "ESP32 smart door lock using an SG90 servo, vibration detection, WiFi web control, voice commands and Telegram emergency alerts.",
        page: "security_door_lock.html"
    },

    {
        id: "smart_home_gesture_control",
        name: "SMART HOME GESTURE CONTROL",
        platform: "Arduino",
        description: "Control smart home devices using hand gestures detected by a webcam and processed with Python and OpenCV.",
        page: "smart_home_gesture.html"
    },

    {
        id: "ai_vision_robot_car",
        name: "AI VISION ROBOT CAR",
        platform: "Arduino",
        description: "Control a robot car using hand gesture detection with Python, OpenCV and MediaPipe, sending movement commands to an Arduino.",
        page: "ai_vision_robot_car.html"
    },

    {
        id: "ai_assisstant",
        name: "AI ASSISTANT",
        platform: "ESP32",
        description: "An AI assistant project using ESP32, capable of voice recognition and natural language processing.",
        page: "ai_assistant.html"
    },
    {
       id: "ai_vision_robot",
        name: "AI VISION ROBOT",
        platform: "ESP32",
        description: "An AI vision robot project using esp32 ,python code, capable of recognizing objects and navigating through web camera input.",
        page: "ai_vision_robot.html"                                                
    },
    {
         id: "offline_google",
         name: "OFFLINE GOOGLE ASSISTANT",
         platform: "ESP32",
         description: "An offline google assistant project using esp32 ,python code, capable of recognizing voice commands and responding without internet.",
         page: "offline_google.html"
    },
    {
        id: "gps_navigation_car",
        name: "GPS NAVIGATION CAR",
        platform: "Arduino",
        description: "An Arduino GPS navigation car project using GPS module and motor driver to navigate through predefined waypoints.",
        page: "gps_navigation_car.html"
    },
    {
        id: "object_avoidance_car",
        name: "OBJECT AVOIDANCE CAR",
        platform: "Arduino",
        description: "An Arduino object avoidance car project using ultrasonic sensors to detect obstacles and navigate around them.",
        page: "object_avoidance_car.html"
    },
    {
        id: "line_follower_car",
        name: "LINE FOLLOWER ROBOT",
        platform: "Arduino",
        description: "An Arduino line follower car project using infrared sensors to follow a line on the ground.",
        page: "line_following_robot.html"
    },
    {
        id: "bluetooth_controlled_car",
        name: "BLUETOOTH CONTROLLED CAR",
        platform: "Arduino",
        description: "An Arduino Bluetooth controlled car project using a Bluetooth module and motor driver to control the car with a smartphone.",
        page: "bluetooth_robot_car.html"
    },
    {
        id: "robo_duck",
        name: "ROBO DUCK",
        platform: "ESP32",
        description: "An ESP32-based robo duck project with simple movement and sound capabilities.",
        page: "robo_duck.html"
    },

     {
        id: "CYBERHAND",
        name: "CYBERHAND",
        platform: "ESP32",
        description: "An ESP32-based cyberhand project with simple movement and sound capabilities.",
        page: "cyberhand.html"
    },
    {
        id: "robotic_arm",
        name: "ROBOTIC ARM",
        platform: "ESP32",
        description: "An ESP32-based robotic arm project with simple movement and sound capabilities.",
        page: "robotic_arm.html"
    },
    {
        id: "auto_plant_watering",
        name: "AUTOMATIC PLANT WATERING SYSTEM",
        platform: "ESP32",
        description: "An ESP32-based automatic plant watering system with soil moisture detection and pump control.",
        page: "auto_plant_watering.html"
    },
    {
        id: "ultrasonic_radar",
        name: "ULTRASONIC RADAR SYSTEM",
        platform: "Arduino",
        description: "An Arduino-based ultrasonic radar system with object detection and distance measurement capabilities.",
        page: "ultrasonic_radar.html"
    },
    {
        id: "gps_tracking",
        name: "GPS TRACKING SYSTEM",
        platform: "Arduino",
        description: "An Arduino-based GPS tracking system with location monitoring and data logging capabilities.",
        page: "gps_tracking.html"
    },
    {
        id: "esp32_cam_streaming",
        name: "ESP32 CAMERA STREAMING",
        platform: "ESP32",
        description: "An ESP32-based camera streaming project with real-time video feed and image capture capabilities.",
        page: "esp32_cam_streaming.html"
    },
    {
        id: "indoor_delivery_robot",
        name: "INDOOR DELIVERY ROBOT",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based indoor delivery robot with obstacle avoidance and navigation capabilities.",
        page: "indoor_delivery_robot.html"
    },
    {
        id: "auto_plant_watering",
        name: "AUTOMATIC PLANT WATERING SYSTEM",
        platform: "ESP32",
        description: "An ESP32-based automatic plant watering system with soil moisture detection and pump control.",
        page: "auto_plant_watering.html"
    },
     {
        id: "raspberry_pi_robot_dog",
        name: "RASPBERRY PI ROBOT DOG",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based raspberry pi robot dog with simple movement and sound capabilities.",
        page: "raspberry_pi_robot_dog.html"
    },
    {
        id: "indoor_mapping_robot",
        name: "INDOOR MAPPING ROBOT",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based indoor mapping robot with LiDAR and odometry capabilities.",
        page: "indoor_mapping_robot.html"
    },
    {
        id: "gesture_controlled_robotic_arm",
        name: "GESTURE CONTROLLED ROBOTIC ARM",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based robotic arm controlled by hand gestures.",
        page: "gesture_controlled_robotic_arm.html"
    },
    {
        id: "autonomous_robot_vacuum",
        name: "AUTONOMOUS ROBOT VACUUM",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based autonomous robot vacuum with navigation and cleaning capabilities.",
        page: "autonomous_robot_vacuum.html"
    },
    {
        id: "smart_parking",
        name: "SMART PARKING SYSTEM",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based smart parking system with number plate recognition and automated barrier control.",
        page: "smart_parking.html"
    },
    {
        id: "ai_traffic_monitoring",
        name: "AI TRAFFIC MONITORING SYSTEM",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based AI traffic monitoring system with vehicle detection and congestion analysis.",
        page: "ai_traffic_monitoring.html"
    },
    {
        id: "ai_face_recognition_door_access",
        name: "AI FACE RECOGNITION DOOR ACCESS SYSTEM",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based AI face recognition door access system with secure authentication.",
        page: "ai_face_recognition_door_access.html"
    },
    {
        id: "sign_language_translator",
        name: "SIGN LANGUAGE TRANSLATOR",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based sign language translator with gesture recognition and text-to-speech capabilities.",
        page: "sign_language_translator.html"
    },
    {
        id: "ai_wildlife_monitoring",
        name: "AI WILDLIFE MONITORING SYSTEM",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based AI wildlife monitoring system with real-time animal detection and GPS tracking.",
        page: "ai_wildlife_monitoring.html"
    },
    {
        id: "ai_industrial_defect_detection",
        name: "AI INDUSTRIAL DEFECT DETECTION",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based AI industrial defect detection system with real-time defect identification.",
        page: "ai_industrial_defect_detection.html"
    },
    {
        id: "autonomous_pipeline_inspection_robot",
        name: "AUTONOMOUS PIPELINE INSPECTION ROBOT",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based autonomous pipeline inspection robot with crack detection and live video streaming.",
        page: "autonomous_pipeline_inspection_robot.html"
    },
    {
        id: "smart_river_water_quality_monitoring",
        name: "SMART RIVER WATER QUALITY MONITORING",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based smart river water quality monitoring system with real-time parameter tracking.",
        page: "smart_river_water_quality_monitoring.html"
    },
    {
        id: "ai_autonomous_security_patrol_robot",
        name: "AI AUTONOMOUS SECURITY PATROL ROBOT",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based AI autonomous security patrol robot with real-time monitoring and alerting capabilities.",
        page: "ai_autonomous_security_patrol_robot.html"
    },
    {
        id: "ai_gesture_controlled_robotic_hand",
        name: "AI GESTURE-CONTROLLED ROBOTIC HAND",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based AI gesture-controlled robotic hand with real-time finger movement reproduction.",
        page: "ai_gesture_controlled_robotic_hand.html"
    },
    {
        id: "ai_smart_attendance",
        name: "AI SMART ATTENDANCE SYSTEM",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based AI smart attendance system with real-time face recognition and attendance tracking.",
        page: "ai_smart_attendance.html"
    },
     {
        id: "smart_air_pollution_monitoring_network",
        name: "SMART AIR POLLUTION MONITORING NETWORK",
        platform: "Raspberry Pi",
        description: "An raspberry pi-based smart air pollution monitoring network with real-time parameter tracking.",
        page: "smart_air_pollution_monitoring_network.html"
    },
    {
        id: "dual_axis_solar_tracker",
        name: "DUAL AXIS SOLAR TRACKER",
        platform: "Arduino",
        description: "An Arduino-based dual axis solar tracker with automatic sun following capabilities.",
        page: "dual_axis_solar_tracker.html"
    },
     {
        id: "fire-fighting-robot",
        name: "FIRE FIGHTING ROBOT",
        platform: "Arduino",
        description: "An Arduino-based fire fighting robot with autonomous flame detection and water spraying capabilities.",
        page: "fire-fighting-robot.html"
    },
     {
        id: "bluetooth-robotic-arm",
        name: "BLUETOOTH ROBOTIC ARM",
        platform: "Arduino",
        description: "An Arduino-based Bluetooth-controlled robotic arm with real-time movement control.",
        page: "bluetooth-robotic-arm.html"
    },
    {
        id: "humanoid-robot",
        name: "HUMANOID ROBOT",
        platform: "Arduino",
        description: "An Arduino-based humanoid robot with walking movements, hand gestures, head movement and voice interaction.",
        page: "humanoid-robot.html"
    },
    {
        id: "quadruped_walking_robot",
        name: "QUADRUPED WALKING ROBOT",
        platform: "Arduino",
        description: "An Arduino-based quadruped walking robot with coordinated leg movements and programmable walking patterns.",
        page: "quadruped_walking_robot.html"
    },
    {
        id: "smart-waste-segregation",
        name: "SMART WASTE SEGREGATION SYSTEM",
        platform: "Arduino",
        description: "An Arduino-based smart waste segregation system with automatic waste detection and sorting capabilities.",
        page: "smart-waste-segregation.html"
    },
    {
        id: "robotic-snake",
        name: "ROBOTIC SNAKE",
        platform: "Arduino",
        description: "An Arduino-based robotic snake with bio-inspired movement and coordinated servo control.",
        page: "robotic-snake.html"
    },
    {
        id: "obstacle_avoiding_drone",
        name: "OBSTACLE AVOIDING DRONE",
        platform: "raspberry pi",
        description: "A Raspberry Pi-based obstacle avoiding drone with autonomous navigation capabilities.",
        page: "obstacle_avoiding_drone.html"
    },
    {
        id: "exoskeleton-monitor",
        name: "EXOSKELETON MONITOR",
        platform: "ESP32",
        description: "An ESP32-based monitoring system for exoskeleton joints with real-time data acquisition.",
        page: "exoskeleton-monitor.html"
    },
    {
        id: "lower-limb-exoskeleton",
        name: "LOWER LIMB EXOSKELETON",
        platform: "ESP32",
        description: "An ESP32-based monitoring system for lower limb exoskeleton joints with real-time data acquisition.",
        page: "lower-limb-exoskeleton.html"
    },
    {
        id: "full-body-exoskeleton",
        name: "FULL BODY EXOSKELETON",
        platform: "ESP32",
        description: "An ESP32-based monitoring system for full-body exoskeleton joints with real-time data acquisition.",
        page: "full-body-exoskeleton.html"
    },
];

const pageParams = new URLSearchParams(window.location.search);
let selectedPlatform = pageParams.get("platform") || "All";

function renderProjects() {
    const grid = document.getElementById("projects-grid");

    const filteredProjects = roboticsProjects.filter(project => {
        return selectedPlatform === "All" ||
               project.platform === selectedPlatform;
    });

    if (filteredProjects.length === 0) {
        grid.innerHTML = `
            <div class="project-empty">
                <h3>No projects added yet!</h3>
                <p>
                    Robotics projects for ${selectedPlatform}
                    will appear here.
                </p>
            </div>
        `;
        return;
    }

    grid.innerHTML = filteredProjects.map(project => `
        <article class="feature-card">
            <div class="feature-icon">🤖</div>
            <p class="eyebrow">${project.platform}</p>
            <h3>${project.name}</h3>
            <p>${project.description}</p>
            <a class="button secondary" href="${project.page}">
                View Project
            </a>
        </article>
    `).join("");
}

document.addEventListener("DOMContentLoaded", () => {

    const filterButtons = document.querySelectorAll(
        ".project-filters button"
    );

    filterButtons.forEach(button => {

        button.classList.toggle(
            "active",
            button.dataset.platform === selectedPlatform
        );

        button.addEventListener("click", () => {
            selectedPlatform = button.dataset.platform;

            filterButtons.forEach(item => {
                item.classList.toggle(
                    "active",
                    item.dataset.platform === selectedPlatform
                );
            });

            renderProjects();
        });
    });

    document.getElementById("project-year").textContent =
        new Date().getFullYear();

    renderProjects();
});
