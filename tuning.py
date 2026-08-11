import usocket as socket
import network
import config
from time import sleep


def tuning():
    running = False

    Kp = config.Kp
    Ki = config.Ki
    Kd = config.Kd

    # --- Connect to WiFi ---
    sta_if = network.WLAN(network.STA_IF)
    sta_if.active(True)
    sta_if.connect(config.ssid, config.password)
    while not sta_if.isconnected():
        print('.', end="")
        sleep(0.25)
    print('Connected to WiFi, IP is: {}'.format(sta_if.ifconfig()[0]))

    # --- Create server ---
    server = socket.socket()
    try:
        server.bind(("0.0.0.0", 80))
        server.listen(1)
        while True:
            client, addr = server.accept()
            try:
                request = client.recv(1024).decode()
                first_line = request.split("\r\n")[0]
                path = first_line.split(" ")[1]

                if path == "/start":
                    running = True
                    response = "Robot Started"

                elif path == "/stop":
                    running = False
                    response = "Robot Stopped"

                # Persist current Kp, Ki, Kd into config.py
                elif path == "/save":
                    with open("config.py", "r") as f:
                        data = f.read()
                    data = data.replace("Kp = {}".format(config.Kp), "Kp = " + str(Kp))
                    data = data.replace("Ki = {}".format(config.Ki), "Ki = " + str(Ki))
                    data = data.replace("Kd = {}".format(config.Kd), "Kd = " + str(Kd))
                    with open("config.py", "w") as f:
                        f.write(data)
                    # keep in-memory reference in sync so repeated saves keep working
                    config.Kp, config.Ki, config.Kd = Kp, Ki, Kd
                    response = "Saved Kp={} Ki={} Kd={}".format(Kp, Ki, Kd)

                elif path.startswith("/pid?"):
                    query = path.split("?")[1]
                    params = {}
                    for item in query.split("&"):
                        key, value = item.split("=")
                        params[key] = value
                    if "kp" in params:
                        Kp = float(params["kp"])
                    if "ki" in params:
                        Ki = float(params["ki"])
                    if "kd" in params:
                        Kd = float(params["kd"])
                    response = "Kp={} Ki={} Kd={}".format(Kp, Ki, Kd)

                else:
                    response = "404"

                client.send(
                    "HTTP/1.1 200 OK\r\n"
                    "Content-Type: text/plain\r\n"
                    "Connection: close\r\n\r\n"
                    + response
                )
            except Exception as e:
                print("Request error:", e)
            finally:
                client.close()
    finally:
        print("Closing socket...")
        server.close()