import struct
import sys

PROTOCOLES = {1: "ICMP", 6: "TCP", 17: "UDP"}


def lire(chemin):
    octets = open(chemin, "rb").read()
    place = 24
    while place < len(octets):
        seconde, micro, taille, _ = struct.unpack("<IIII", octets[place:place + 16])
        trame = octets[place + 16:place + 16 + taille]
        place += 16 + taille
        ip = trame[14:]
        debut = (ip[0] & 15) * 4
        corps = ip[debut:struct.unpack(">H", ip[2:4])[0]]
        paquet = {"temps": seconde + micro / 1e6, "protocole": PROTOCOLES.get(ip[9], str(ip[9])), "de": ".".join(map(str, ip[12:16])), "vers": ".".join(map(str, ip[16:20]))}
        if ip[9] == 6:
            paquet["port_de"], paquet["port_vers"], paquet["sequence"] = struct.unpack(">HHI", corps[:8])
            paquet["donnees"] = corps[(corps[12] >> 4) * 4:]
        elif ip[9] == 17:
            paquet["port_de"], paquet["port_vers"] = struct.unpack(">HH", corps[:4])
            paquet["donnees"] = corps[8:]
        else:
            paquet["donnees"] = corps[8:]
        yield paquet


if __name__ == "__main__":
    for numero, x in enumerate(lire(sys.argv[1] if len(sys.argv) > 1 else "capture.pcap"), 1):
        de = x["de"] + (f":{x['port_de']}" if "port_de" in x else "")
        vers = x["vers"] + (f":{x['port_vers']}" if "port_vers" in x else "")
        suite = f" seq={x['sequence']}" if "sequence" in x else ""
        print(f"{numero:4} {x['temps'] % 1000:8.3f} {x['protocole']:4} {de:21} > {vers:21}{suite} {x['donnees'].decode('latin-1').encode('unicode_escape').decode()}")
