<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Neon Air Draw</title>
    
    <script src="https://cdn.jsdelivr.net/npm/@mediapipe/hands/hands.js" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/@mediapipe/camera_utils/camera_utils.js" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/@mediapipe/drawing_utils/drawing_utils.js" crossorigin="anonymous"></script>

    <style>
        body {
            margin: 0;
            padding: 0;
            background: #0a0a0a;
            color: white;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        #controls {
            position: absolute;
            top: 20px;
            z-index: 10;
            background: rgba(20, 20, 20, 0.8);
            padding: 15px 25px;
            border-radius: 50px;
            display: flex;
            gap: 20px;
            align-items: center;
            backdrop-filter: blur(10px);
            border: 1px solid #333;
        }

        .control-group { display: flex; align-items: center; gap: 10px; }
        
        input[type="color"] {
            border: none;
            width: 30px;
            height: 30px;
            cursor: pointer;
            background: none;
        }

        #status {
            position: absolute;
            bottom: 20px;
            left: 20px;
            font-size: 1.2rem;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 2px;
        }

        canvas { position: absolute; top: 0; left: 0; }
        #output_canvas { z-index: 5; }
        #video_input { transform: scaleX(-1); display: none; }
        
        .indicator {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 8px;
        }
    </style>
</head>
<body>

    <div id="controls">
        <div class="control-group">
            <label>Neon Color:</label>
            <input type="color" id="colorPicker" value="#00f2ff">
        </div>
        <div class="control-group">
            <label>Brush Size:</label>
            <input type="range" id="brushSize" min="2" max="20" value="8">
        </div>
        <div id="gesture_hint" style="color: #888; font-size: 0.8rem;">
            ☝️ Draw | 🖐️ Erase | ✊ Pause
        </div>
    </div>

    <div id="status"><span class="indicator" id="status_led"></span><span id="status_text">Initializing...</span></div>

    <video id="video_input"></video>
    <canvas id="drawing_canvas"></canvas>
    <canvas id="output_canvas"></canvas>

    <script>
        const videoElement = document.getElementById('video_input');
        const outputCanvas = document.getElementById('output_canvas');
        const drawingCanvas = document.getElementById('drawing_canvas');
        const outCtx = outputCanvas.getContext('2d');
        const drawCtx = drawingCanvas.getContext('2d');
        
        const colorPicker = document.getElementById('colorPicker');
        const brushSize = document.getElementById('brushSize');
        const statusText = document.getElementById('status_text');
        const statusLed = document.getElementById('status_led');

        let lastX = 0;
        let lastY = 0;
        let isDrawing = false;

        function resize() {
            outputCanvas.width = window.innerWidth;
            outputCanvas.height = window.innerHeight;
            drawingCanvas.width = window.innerWidth;
            drawingCanvas.height = window.innerHeight;
            // Maintain drawing on resize by clearing with dark bg
            drawCtx.lineCap = 'round';
            drawCtx.lineJoin = 'round';
        }
        window.addEventListener('resize', resize);
        resize();

        function getDistance(p1, p2) {
            return Math.hypot(p1.x - p2.x, p1.y - p2.y);
        }

        function onResults(results) {
            // Clear the UI layer
            outCtx.save();
            outCtx.clearRect(0, 0, outputCanvas.width, outputCanvas.height);
            
            // Mirror the webcam feed subtly in the background if desired
            // outCtx.globalAlpha = 0.2;
            // outCtx.translate(outputCanvas.width, 0);
            // outCtx.scale(-1, 1);
            // outCtx.drawImage(results.image, 0, 0, outputCanvas.width, outputCanvas.height);
            // outCtx.restore();

            if (results.multiHandLandmarks && results.multiHandLandmarks.length > 0) {
                const landmarks = results.multiHandLandmarks[0];
                
                // Finger IDs: 8 is Index Tip, 4 is Thumb Tip, 12 Middle Tip, 0 Wrist
                const indexTip = landmarks[8];
                const thumbTip = landmarks[4];
                const middleTip = landmarks[12];
                const ringTip = landmarks[16];
                const pinkyTip = landmarks[20];

                const x = (1 - indexTip.x) * outputCanvas.width;
                const y = indexTip.y * outputCanvas.height;

                // Gesture Logic
                const distIndexThumb = getDistance(indexTip, thumbTip);
                const distMiddleThumb = getDistance(middleTip, thumbTip);
                
                // Determine State
                // 1. Open Palm (Erase): All fingers spread from thumb
                const isOpenPalm = distIndexThumb > 0.15 && distMiddleThumb > 0.15;
                
                // 2. Closed Fist (Pause): All tips very close to wrist/base
                const isFist = getDistance(indexTip, landmarks[0]) < 0.2;

                if (isFist) {
                    statusText.innerText = "Paused";
                    statusLed.style.backgroundColor = "orange";
                    isDrawing = false;
                } else if (isOpenPalm) {
                    statusText.innerText = "Erasing";
                    statusLed.style.backgroundColor = "red";
                    drawCtx.clearRect(0, 0, drawingCanvas.width, drawingCanvas.height);
                    isDrawing = false;
                } else {
                    statusText.innerText = "Drawing";
                    statusLed.style.backgroundColor = "#00ff00";
                    
                    if (!isDrawing) {
                        isDrawing = true;
                    } else {
                        // Draw Neon Line
                        drawCtx.beginPath();
                        drawCtx.moveTo(lastX, lastY);
                        drawCtx.lineTo(x, y);
                        
                        // Neon Glow Effect
                        drawCtx.strokeStyle = colorPicker.value;
                        drawCtx.lineWidth = brushSize.value;
                        drawCtx.shadowBlur = 15;
                        drawCtx.shadowColor = colorPicker.value;
                        
                        drawCtx.stroke();
                    }
                }

                lastX = x;
                lastY = y;

                // Visual tracker on UI layer
                outCtx.beginPath();
                outCtx.arc(x, y, 10, 0, 2 * Math.PI);
                outCtx.fillStyle = "white";
                outCtx.fill();
            } else {
                isDrawing = false;
                statusText.innerText = "No Hand Detected";
                statusLed.style.backgroundColor = "#333";
            }
            outCtx.restore();
        }

        const hands = new Hands({
            locateFile: (file) => `https://cdn.jsdelivr.net/npm/@mediapipe/hands/${file}`
        });

        hands.setOptions({
            maxNumHands: 1,
            modelComplexity: 1,
            minDetectionConfidence: 0.7,
            minTrackingConfidence: 0.7
        });

        hands.onResults(onResults);

        const camera = new Camera(videoElement, {
            onFrame: async () => {
                await hands.send({image: videoElement});
            },
            width: 1280,
            height: 720
        });
        camera.start();
    </script>
</body>
</html>