from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.ilogger_manager import ILoggerManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.logger.logger_manager import LoggerManager


class LoggerFactory:
    logger_manager: ILoggerManager = None

    @staticmethod
    def get_logger_manager() -> ILoggerManager:
        if LoggerFactory.logger_manager is None:
            LoggerFactory.logger_manager = LoggerManager()
        return LoggerFactory.logger_manager
