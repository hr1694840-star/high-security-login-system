from flask import Flask, request, render_template_string
import cv2
import os
from datetime import datetime

app = Flask(__name__)

correct_password = "secure123"
attempts = 0
max_attempts = 3

# folder for intruder images
if not os.path.exists("intruder"):
    os.makedirs("intruder")

def capture_intruder():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()

    if ret:
        filename = "intruder/intruder_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".jpg"
        cv2.imwrite(filename, frame)

    cam.release()


html_page = """

<!DOCTYPE html>
<html>
<head>

<title>High Security System</title>

<style>

body{
background:black;
color:white;
font-family:Arial;
text-align:center;
margin-top:120px;
}

.container{
background:#111;
padding:40px;
width:380px;
margin:auto;
border-radius:10px;
box-shadow:0px 0px 20px red;
}

input{
padding:10px;
width:90%;
margin:10px;
}

button{
padding:10px 20px;
background:red;
color:white;
border:none;
cursor:pointer;
}

.message{
margin-top:20px;
font-size:18px;
color:yellow;
}

.data{
margin-top:20px;
background:#222;
padding:15px;
border-radius:8px;
text-align:left;
}

</style>

</head>

<body>

<div class="container">

<h1>🔐 High Security Login</h1>

<form method="POST">

<input type="text" name="username" placeholder="Enter Your Name" required>

<input type="password" name="password" placeholder="Enter Password" required>

<br>

<button type="submit">Access System</button>

</form>

<p class="message">{{message}}</p>

{% if data %}
<div class="data">

<h3>📚 Missile Technology (Educational Information)</h3>

<p>{{data}}</p>

<p><b>Login recorded for:</b> {{user}}</p>

</div>
{% endif %}

</div>

<audio id="alarmSound" loop>
<source src="https://actions.google.com/sounds/v1/alarms/alarm_clock.ogg">
</audio>

<script>

function startAlarm(){
    var alarm = document.getElementById("alarmSound");

    alarm.volume = 1.0;

    alarm.play().catch(function(){
        alert("🚨 SECURITY ALERT! SYSTEM BLOCKED 🚨");
        alarm.play();
    });
}

window.onload = startAlarm;

</script>

</body>
</html>

"""


@app.route("/", methods=["GET","POST"])
def login():

    global attempts

    message = ""
    data = ""
    user = ""
    alarm = False

    if request.method == "POST":

        password = request.form["password"]
        user = request.form["username"]

        if attempts >= max_attempts:
            message = "🚨 SYSTEM BLOCKED! Alarm Activated!"
            alarm = True

        else:

            if password == correct_password:

                message = "✅ Access Granted"
                attempts = 0

                data = """
Missiles are guided weapons designed to travel through the air and reach a target.
They are widely used in defense systems by many countries.

Basic working principle:
1. Propulsion System – A rocket engine or jet engine pushes the missile forward.
2. Guidance System – Sensors and computers guide the missile toward its target.
3. Control System – Small fins or thrusters adjust direction during flight.
4. Payload – The missile may carry different types of payload depending on its purpose.

Types of missiles include:
• Surface-to-Air Missiles (SAM)
• Surface-to-Surface Missiles
• Air-to-Air Missiles
• Cruise Missiles
• Ballistic Missiles

Missile technology is mainly studied in aerospace engineering,
defense research, and space exploration programs.
"""

            else:

                attempts += 1
                capture_intruder()

                remaining = max_attempts - attempts

                if attempts >= max_attempts:

                    message = "🚨 SYSTEM BLOCKED! Alarm Activated!"
                    alarm = True

                else:

                    message = f"❌ Wrong Password! {remaining} attempts left"

    return render_template_string(
        html_page,
        message=message,
        data=data,
        user=user,
        alarm=alarm
    )


app.run(debug=True)