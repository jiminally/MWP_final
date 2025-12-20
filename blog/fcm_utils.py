# Firebase 없이 PythonAnywhere 배포
# PythonAnywhere에서는 Firebase 비활성화됨

import logging

logger = logging.getLogger(__name__)


def send_fcm_notification(token, title, body, data=None):
    """
    FCM 푸시 알림 전송 (단일 디바이스) - PythonAnywhere에서는 비활성화
    """
    logger.warning('⚠️ Firebase가 비활성화되어 있습니다 (PythonAnywhere)')
    return False


def send_fcm_to_multiple(tokens, title, body, data=None):
    """
    여러 디바이스에 FCM 푸시 알림 전송 - PythonAnywhere에서는 비활성화
    """
    logger.warning('⚠️ Firebase가 비활성화되어 있습니다 (PythonAnywhere)')
    
    return {
        'success_count': 0,
        'failure_count': 0,
        'error': 'Firebase disabled on PythonAnywhere'
    }