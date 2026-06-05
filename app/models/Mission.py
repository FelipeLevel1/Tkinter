from app import db

class Mission(db.Model):
    __tablename__ = 'mission'
    __table_args__ = {'sqlite_autoincrement': True}
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    release_date = db.Column(db.Float)
    endpoint = db.Column(db.Float)
    mission_state = db.Column(db.Integer)
    crew = db.Column(db.Integer)
    payload = db.Column(db.Float)
    duration = db.Column(db.Float)
    cast = db.Column(db.Integer)
    status = db.Column(db.Integer)

    def __init__(self, name, release_date, endpoint, mission_state, crew, payload, duration, cast, status):
        self.name = name
        self.release_date = release_date
        self.endpoint = endpoint
        self.mission_state = mission_state
        self.crew = crew
        self.payload = payload
        self.duration = duration
        self.cast = cast
        self.status = status

    @classmethod
    def save_mission(cls, name, release_date, endpoint, mission_state, crew, payload, duration, cast, status):
        try:
            # Usamos 'cls' para criar a nova missão
            add_banco = cls(name, release_date, endpoint, mission_state, crew, payload, duration, cast, status)
            db.session.add(add_banco)
            db.session.commit()
            return True
        except Exception as e:
            print(e)
            return False

    @classmethod
    def update_mission(cls, id, name, release_date, endpoint, mission_state, crew, payload, duration, cast, status):
        try:
            missao = cls.query.get(id)
            
            if missao is None:
                print(f"Erro: Missão com ID {id} não foi encontrada no banco.")
                return False

            missao.name = name
            missao.release_date = release_date
            missao.endpoint = endpoint
            missao.mission_state = mission_state
            missao.crew = crew
            missao.payload = payload
            missao.duration = duration
            missao.cast = cast
            missao.status = status
            
            db.session.commit()
            return True
            
        except Exception as e:
            print(e)
            db.session.rollback()
            return False

    @classmethod
    def delete_mission(cls, id):
        try:
            cls.query.filter(cls.id == id).delete()
            db.session.commit() 
            return True
        except Exception as e:
            print(e)
            return False