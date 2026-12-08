import logging
import sys

def error_message_details(error,details:sys):
    _,_,exc_tb =details.exc_info()
    if exc_tb is None:
        return str(error)
    filename= exc_tb.tb_frame.f_code.co_filename
    linenumber= exc_tb.tb_lineno
    
    error_message = "Error occured while executing python script name [{0}] line numbe[{1}] error message [{2}]".format(
        filename,
        linenumber,
        str(error)
    )
    return error_message


class CustomException(Exception):
    def __init__(self,message,details:sys):
        super().__init__(message)
        self.message=error_message_details(message,details)

    def __str__(self):
        return self.message 


    