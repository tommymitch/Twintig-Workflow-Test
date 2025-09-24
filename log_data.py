import os
import time

import ximu3


def connect(device_name: str) -> ximu3.Connection:
    devices = ximu3.PortScanner.scan()

    time.sleep(0.5)

    devices = [d for d in devices if d.device_name == device_name]

    if not devices:
        raise Exception(f"Unable to find {device_name}")

    connection = ximu3.Connection(devices[0].connection_info)

    result = connection.open()

    if result != ximu3.RESULT_OK:
        raise Exception(f"Unable to open connection {connection.get_info().to_string()}. {ximu3.result_to_string(result)}")

    return connection


def send_timestamp(connection: ximu3.Connection) -> None:
    responses = connection.send_commands([f'{{"timestamp":{time.time_ns() // 1000}}}'], 0, 500)

    if not responses:
        raise Exception(f"No response to note command for {connection.get_info()}")

    command_message = ximu3.CommandMessage.parse(responses[0])

    if command_message.error:
        raise Exception(command_message.error)


pads_connection = connect("Twintig Tap Pads")
glove_connection = connect("Twintig Carpus")

data_logger = ximu3.DataLogger(os.path.dirname(os.path.abspath(__file__)), "Test", [pads_connection, glove_connection])

result = data_logger.get_result()

if result != ximu3.RESULT_OK:
    raise Exception(f"Data logger failed. {ximu3.result_to_string(result)}")

send_timestamp(pads_connection)
send_timestamp(glove_connection)

input("Press Enter to stop logging")
