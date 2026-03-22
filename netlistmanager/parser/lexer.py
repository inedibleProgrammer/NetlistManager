class Lexer():
    def __init__(self, source_stream=None):
        self.source_stream = source_stream

    def add_logger(self, logger):
        self.logger = logger

    def get_next_token(self):
        pass
