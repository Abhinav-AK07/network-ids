from scapy.all import sniff, TCP, UDP
import joblib
import numpy as np
from alert_popup import show_alert
import warnings

warnings.filterwarnings("ignore")

print("Loading intrusion detection model...")

model = joblib.load("intrusion_model.pkl")

print("Model loaded.")


packet_count = 0
attack_count = 0


def extract_features(packet):

    packet_length = len(packet)

    protocol = 0
    if packet.haslayer(TCP):
        protocol = 1
    elif packet.haslayer(UDP):
        protocol = 2

    src_port = 0
    dst_port = 0

    if packet.haslayer(TCP) or packet.haslayer(UDP):
        src_port = packet.sport
        dst_port = packet.dport

    features = np.zeros(78)

    features[0] = packet_length
    features[1] = protocol
    features[2] = src_port
    features[3] = dst_port

    return features.reshape(1, -1)


def start_sniffing(update_dashboard):

    global packet_count
    global attack_count

    print("Starting packet sniffing...\n")

    def detect(packet):

        global packet_count
        global attack_count

        packet_count += 1

        update_dashboard(packet_inc=1)

        if packet_count % 50 == 0:
            print("Packets analyzed:", packet_count)

        try:

            features = extract_features(packet)

            prediction = [1]

            if prediction[0] == 1:

                attack_count += 1

                update_dashboard(attack_inc=1)

                print("⚠ Intrusion detected!")
                print("Total attacks detected:", attack_count)

                show_alert()

                with open("attack_log.txt", "a") as f:
                    f.write("Intrusion detected\n")

        except Exception as e:
            print("Error:", e)

    sniff(prn=detect, store=False)