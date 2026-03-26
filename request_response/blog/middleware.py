class LoggerMiddleWare:
    """ custom logging middleware"""
    def __init__(self,get_response):
        self.get_response = get_response 
    
    def __call__(self,request):
        print(request.path)
        return self.get_response(request)