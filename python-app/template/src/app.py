from flask import Flask, Blueprint, jsonify
import datetime
import socket


app = Flask(__name__)

# Every route is served under the environment chosen in Backstage,
# e.g. /dev/api/v1/info or /prod/api/v1/info
api = Blueprint('api', __name__, url_prefix='/${{values.app_env}}')


@api.route('/api/v1/info')
def info():
    return jsonify({
        'time': datetime.datetime.now().strftime("%I:%M:%S%p  on %B %d, %Y"),
        'hostname': socket.gethostname(),
        'message': 'You are doing great, little human! hurray <3',
        'deployed_on': 'kubernetes',
        "app_name": "${{values.app_name}}",
        "app_env": "${{values.app_env}}"
    })


@api.route('/api/v1/healthz')
def health():
    # Do an actual check here
    return jsonify({'status': 'up'}), 200


app.register_blueprint(api)

if __name__ == '__main__':
    app.run(host="0.0.0.0")
