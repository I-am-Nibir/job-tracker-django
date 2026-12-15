import logging
from django.utils import timezone
logger=logging.getLogger(__name__)
class RequestLoggerMiddleware:
    def __init__(self,get_response): self.get_response=get_response
    def __call__(self,request):
        now=timezone.localtime(timezone.now()).strftime('%Y-%m-%d %I:%M %p')
        message=f"---------------------------------\nTime : {now}\nMethod : {request.method}\nPath : {request.path}\n---------------------------------"
        print(message); logger.info(message)
        return self.get_response(request)
