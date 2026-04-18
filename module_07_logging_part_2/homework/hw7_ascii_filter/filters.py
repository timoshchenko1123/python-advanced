import logging

def is_ascii(text: str) -> bool:
    return all(ord(char) < 128 for char in text)

class AsciiFilter(logging.Filter):
    def filter(self, record) -> bool:
        msg_ascii = is_ascii(record.getMessage())
        args_ascii = all(is_ascii(str(arg)) for arg in record.args) if record.args else True
        return msg_ascii and args_ascii