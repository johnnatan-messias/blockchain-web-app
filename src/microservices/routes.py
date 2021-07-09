from hashlib import sha512

from flask import Blueprint, jsonify, request
from flask_httpauth import HTTPBasicAuth
from gateways import RepositoryRDBMS
from utils import LoggerFactory

from microservices import login_credentials

repository = RepositoryRDBMS.Instance()
auth = HTTPBasicAuth()


"""
The basic concept of blueprints is that they record operations to execute when registered on an application. 
Flask associates view functions with blueprints when dispatching requests and generating URLs from one endpoint 
to another.
http://flask.pocoo.org/docs/0.12/blueprints/
"""
routes_blueprint = Blueprint("routes_blueprint", __name__)

logger_route_response_2xx = LoggerFactory.get_logger(
    "logger_route_response_2xx")


@auth.verify_password
def verify_password(username, password):
    if username in login_credentials.users:
        if login_credentials.users[username]['password'] == sha512(password.encode()).hexdigest():
            return True
    return False


@routes_blueprint.route('/api/mempool/get_status')
# @auth.login_required
def get_mempool_stats():
    logger_route_response_2xx.info(">>> Connection resquested by %s on %s" % (
        request.remote_addr, request.base_url))
    logger_route_response_2xx.info(">>> STARTED get_mempool_stats")
    response = {'status': 'successful',
                'response': repository.get_status_bucket()}
    return jsonify(response)


@routes_blueprint.route('/api/mempool/get_status_feerate_dist')
def get_mempool_stats_feerate_dist():
    logger_route_response_2xx.info(">>> Connection resquested by %s on %s" % (
        request.remote_addr, request.base_url))
    logger_route_response_2xx.info(
        ">>> STARTED get_mempool_stats_feerate_dist")
    response = {'status': 'successful',
                'response': repository.get_status_feerate_dist()}
    return jsonify(response)


@routes_blueprint.route('/api/mempool/get_btc_estimatefee')
def get_mempoo_btc_estimatefee():
    logger_route_response_2xx.info(">>> Connection resquested by %s on %s" % (
        request.remote_addr, request.base_url))
    logger_route_response_2xx.info(">>> STARTED get_btc_estimatefee")
    response = {'status': 'successful',
                'response': repository.get_btc_estimatefee()}
    return jsonify(response)


'''

# curl --noproxy "*" --verbose -u john:john123 -H "Content-type: application/json" -d '{"key": "value"}' -i -k https://127.0.0.1:5000/api/microservice_1
@routes_blueprint.route('/api/microservice_1', methods=['POST'])
@auth.login_required
def run_microservice_1():
    # run your code here before log
    logger_route_response_2xx.info(">>> Connection resquested by %s on %s" % (request.remote_addr, request.base_url))
    logger_route_response_2xx.info(">>> STARTED run_microservice_1")
    response = {'status': 'successful', 'response': 'Put your message here'}
    if request.headers['Content-Type'] == 'application/json':
        response['response'] = request.json
    return jsonify(response)


# curl --noproxy "*" --verbose -u john:john123 -i -k https://127.0.0.1:5000/api/microservice_2
@routes_blueprint.route('/api/microservice_2')
@auth.login_required
def run_microservice_2():
    # run your code here before log
    logger_route_response_2xx.info(">>> Connection resquested by %s on %s" % (request.remote_addr, request.base_url))
    logger_route_response_2xx.info(">>> STARTED run_microservice_2")
    response = {'status': 'successful', 'response': 'Put your message here'}
    return jsonify(response)


# curl --noproxy "*" --verbose -u john:john123 -i -k https://127.0.0.1:5000/api/microservice_will_throw_exception
@routes_blueprint.route('/api/microservice_will_throw_exception')
@auth.login_required
def run_microservice_will_throw_exception():
    # run your code here before log
    logger_route_response_2xx.info(">>> Connection resquested by %s on %s" % (request.remote_addr, request.base_url))
    logger_route_response_2xx.info(">>> STARTED run_microservice_will_throw_exception")
    response = {'status': 'successful', 'response': 'Put your message here'}
    raise Exception("FAILURE(run_microservice_will_throw_exception). This message must be logged")


# curl --noproxy "*" --verbose -u john:john123 -i -k https://127.0.0.1:5000/api/microservice_3/<str:variable_one>/<str:variable_two>
@routes_blueprint.route('/api/microservice_3/<string:variable_one>', methods=['GET'])
@routes_blueprint.route('/api/microservice_3/<string:variable_one>/<string:variable_two>', methods=['GET'])
@auth.login_required
def run_microservice_3(variable_one, variable_two=None):
    # run your code here before log
    logger_route_response_2xx.info(">>> Connection resquested by %s on %s" % (request.remote_addr, request.base_url))
    if variable_two is None:
        logger_route_response_2xx.info(">>> STARTED run_microservice_3. variable_one=["+variable_one+"]")
    else:
        logger_route_response_2xx.info(
        ">>> STARTED run_microservice_2. variable_one=[" + variable_one + "] variable_two=[" + variable_two + "]")
    response = {'status': 'successful', 'response': 'Put your message here'}
    return jsonify(response)
'''
