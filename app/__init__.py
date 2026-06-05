from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy 
from flask_restful import Api 
from flask_cors import CORS # autorizar o acesso
app = Flask(__name__, template_folder='.')
CORS(app)
api = Api(app)
#configuração com banco de dados
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crud4.db'
db = SQLAlchemy(app)
from app.models.Mission import Mission
with app.app_context():
    db.create_all()

from app.view.reso_mission import Index, MissionCreate, MissionUpdate, MissionDelete
api.add_resource(MissionCreate, '/criar')
api.add_resource(MissionUpdate, '/atualizar')
api.add_resource(MissionDelete, '/deletar')


@app.route("/")
def render_index_page():
    missions_dataset = Mission.query.all()
    return render_template("index.html", missions=missions_dataset)