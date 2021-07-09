from flask import Blueprint, jsonify, make_response, request

from utils import LoggerFactory

error_handler_blueprint = Blueprint('error_handler_blueprint', __name__)


logger = LoggerFactory.get_logger("logger_route_response_4xx")


@error_handler_blueprint.app_errorhandler(400)
def bad_request(error):
    response = jsonify({'status': 'error', 'response': 'Bad Request'})
    logger.error(">>> %s: Connection resquested by %s on %s" %
                 (error, request.remote_addr, request.base_url), exc_info=True)
    return make_response(response, 400)


@error_handler_blueprint.app_errorhandler(404)
def not_found(error):
    response = jsonify({'status': 'error', 'response': 'Not Found'})
    logger.error(">>> %s: Connection resquested by %s on %s" %
                 (error, request.remote_addr, request.base_url), exc_info=False)
    return make_response(response, 404)


@error_handler_blueprint.app_errorhandler(405)
def not_allowed(error):
    response = jsonify({'status': 'error', 'response': 'Not Allowed'})
    logger.error(">>> %s: Connection resquested by %s on %s" %
                 (error, request.remote_addr, request.base_url), exc_info=False)
    return make_response(response, 405)


@error_handler_blueprint.errorhandler(401)
def unauthorized(error):
    response = jsonify({'status': 'error', 'response': 'Unauthorized Access'})
    logger.error(">>> %s: Connection resquested by %s on %s" %
                 (error, request.remote_addr, request.base_url), exc_info=False)
    return make_response(response, 401)


@error_handler_blueprint.app_errorhandler(500)
def unauthorized(error):
    response = jsonify({'status': 'error', 'response': 'Internal Error'})
    logger.error(">>> %s: Connection resquested by %s on %s" %
                 (error, request.remote_addr, request.base_url), exc_info=True)
    return make_response(response, 500)
