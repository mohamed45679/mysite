import time
import logging

logger = logging.getLogger(__name__)

class SimpleTimingMiddleware:
    """
    يحسب زمن معالجة كل طلب ويطبعه.
    ضع هذا الميدلواير في settings.MIDDLEWARE (أعلى/أسفل حسب الحاجة).
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()
        # قبل معالجة الـ view
        logger.debug("Middleware: start processing %s", request.path)
        response = self.get_response(request)
        # بعد معالجة الـ view
        elapsed = (time.time() - start) * 1000  # بالملي ثانية
        logger.info("Middleware: %s processed in %.2f ms", request.path, elapsed)
        return response
