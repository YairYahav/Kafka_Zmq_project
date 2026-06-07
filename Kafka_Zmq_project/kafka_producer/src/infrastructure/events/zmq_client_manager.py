
import zmq

from Kafka_Zmq_project.kafka_producer.src.globals.enums.response_status import ResponseStatus
from Kafka_Zmq_project.kafka_producer.src.globals.consts.const_strings import ConstStrings
from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.izmq_client_manager import IZmqClientManager
from Kafka_Zmq_project.kafka_producer.src.model.data_classes.zmq_request import ZmqRequest
from Kafka_Zmq_project.kafka_producer.src.model.data_classes.zmq_response import ZmqResponse


class ZmqClientManager(IZmqClientManager):
    def __init__(self, host: str, port: int):
        self._context = zmq.Context()
        self._socket = self._context.socket(zmq.REQ)
        self._address = f"{ConstStrings.BASE_TCP_CONNECTION_STRINGS}{host}:{port}"

    def start(self) -> None:
        self._socket.connect(self._address)

    def stop(self) -> None:
        self._socket.close()

    def send_request(self, request: ZmqRequest) -> ZmqResponse:
        try:
            self._socket.send_json(request.to_json())
            response = self._socket.recv_json()
            return ZmqResponse.from_json(response)
        except Exception as e:
            return ZmqResponse(
                status=ResponseStatus.ERROR,
                data={ConstStrings.ERROR_MESSAGE: str(e)}
            )
