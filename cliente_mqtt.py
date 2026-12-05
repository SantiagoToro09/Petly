import json
import paho.mqtt.client as mqtt


class ClienteMQTTPetly:
    def __init__(self, broker="broker.hivemq.com", puerto=1883):
        self.__broker = broker
        self.__puerto = puerto
        self.__topic_dispensador = "petly/santiago/dispensador"
        self.__topic_alerta = "petly/santiago/alerta"
        self.__conectado = False

        self.__cliente = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.__cliente.on_connect = self.__al_conectar

    def __al_conectar(self, client, userdata, flags, reason_code, properties):
        if reason_code == 0:
            self.__conectado = True

    def conectar(self):
        try:
            self.__cliente.connect(self.__broker, self.__puerto, 60)
            self.__cliente.loop_start()
        except Exception as e:
            print(f"Error conectando al broker MQTT: {e}")

    def desconectar(self):
        self.__cliente.loop_stop()
        self.__cliente.disconnect()

    def esta_conectado(self):
        return self.__conectado

    def activar_dispensador(self, mascota):
        mensaje = json.dumps({"accion": "DISPENSAR", "mascota": mascota})
        self.__cliente.publish(self.__topic_dispensador, mensaje)

    def activar_alerta_clinica(self, mascota, estado="ON"):
        mensaje = json.dumps({"accion": "ALERTA", "mascota": mascota, "estado": estado})
        self.__cliente.publish(self.__topic_alerta, mensaje)