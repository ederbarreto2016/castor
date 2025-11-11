from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os
from sqlalchemy import func

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///gastos.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Corrigir URL do PostgreSQL para Heroku
if app.config['SQLALCHEMY_DATABASE_URI'].startswith('postgres://'):
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config['SQLALCHEMY_DATABASE_URI'].replace('postgres://', 'postgresql://', 1)

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Por favor, faça login para acessar esta página.'

# Modelos
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    rendas = db.relationship('Renda', backref='user', lazy=True, cascade='all, delete-orphan')
    gastos = db.relationship('Gasto', backref='user', lazy=True, cascade='all, delete-orphan')

class Renda(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    descricao = db.Column(db.String(200), nullable=False)
    valor = db.Column(db.Float, nullable=False)
    data = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Gasto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    descricao = db.Column(db.String(200), nullable=False)
    valor = db.Column(db.Float, nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    data = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Rotas de autenticação
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Usuário ou senha incorretos', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if password != confirm_password:
            flash('As senhas não coincidem', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(username=username).first():
            flash('Usuário já existe', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email já cadastrado', 'error')
            return render_template('register.html')
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Conta criada com sucesso! Faça login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# Dashboard
@app.route('/dashboard')
@login_required
def dashboard():
    hoje = datetime.now().date()
    mes_atual = hoje.replace(day=1)
    
    # Total de rendas do mês
    total_rendas = db.session.query(func.sum(Renda.valor)).filter(
        Renda.user_id == current_user.id,
        Renda.data >= mes_atual
    ).scalar() or 0
    
    # Total de gastos do mês
    total_gastos = db.session.query(func.sum(Gasto.valor)).filter(
        Gasto.user_id == current_user.id,
        Gasto.data >= mes_atual
    ).scalar() or 0
    
    saldo = total_rendas - total_gastos
    
    # Últimos gastos
    ultimos_gastos = Gasto.query.filter_by(user_id=current_user.id).order_by(Gasto.data.desc()).limit(5).all()
    
    return render_template('dashboard.html', 
                         total_rendas=total_rendas,
                         total_gastos=total_gastos,
                         saldo=saldo,
                         ultimos_gastos=ultimos_gastos)

# Rotas de Rendas
@app.route('/rendas')
@login_required
def rendas():
    rendas_list = Renda.query.filter_by(user_id=current_user.id).order_by(Renda.data.desc()).all()
    return render_template('rendas.html', rendas=rendas_list)

@app.route('/api/rendas', methods=['POST'])
@login_required
def add_renda():
    data = request.get_json()
    renda = Renda(
        user_id=current_user.id,
        descricao=data['descricao'],
        valor=float(data['valor']),
        data=datetime.strptime(data['data'], '%Y-%m-%d').date()
    )
    db.session.add(renda)
    db.session.commit()
    return jsonify({'success': True, 'id': renda.id})

@app.route('/api/rendas/<int:id>', methods=['DELETE'])
@login_required
def delete_renda(id):
    renda = Renda.query.get_or_404(id)
    if renda.user_id != current_user.id:
        return jsonify({'success': False, 'error': 'Não autorizado'}), 403
    db.session.delete(renda)
    db.session.commit()
    return jsonify({'success': True})

# Rotas de Gastos
@app.route('/gastos')
@login_required
def gastos():
    gastos_list = Gasto.query.filter_by(user_id=current_user.id).order_by(Gasto.data.desc()).all()
    categorias = db.session.query(Gasto.categoria).filter_by(user_id=current_user.id).distinct().all()
    categorias = [cat[0] for cat in categorias]
    return render_template('gastos.html', gastos=gastos_list, categorias=categorias)

@app.route('/api/gastos', methods=['POST'])
@login_required
def add_gasto():
    data = request.get_json()
    gasto = Gasto(
        user_id=current_user.id,
        descricao=data['descricao'],
        valor=float(data['valor']),
        categoria=data['categoria'],
        data=datetime.strptime(data['data'], '%Y-%m-%d').date()
    )
    db.session.add(gasto)
    db.session.commit()
    return jsonify({'success': True, 'id': gasto.id})

@app.route('/api/gastos/<int:id>', methods=['DELETE'])
@login_required
def delete_gasto(id):
    gasto = Gasto.query.get_or_404(id)
    if gasto.user_id != current_user.id:
        return jsonify({'success': False, 'error': 'Não autorizado'}), 403
    db.session.delete(gasto)
    db.session.commit()
    return jsonify({'success': True})

# API para gráficos e estatísticas
@app.route('/api/estatisticas')
@login_required
def estatisticas():
    hoje = datetime.now().date()
    mes_atual = hoje.replace(day=1)
    
    # Gastos por categoria no mês
    gastos_por_categoria = db.session.query(
        Gasto.categoria,
        func.sum(Gasto.valor).label('total')
    ).filter(
        Gasto.user_id == current_user.id,
        Gasto.data >= mes_atual
    ).group_by(Gasto.categoria).all()
    
    categorias = [item[0] for item in gastos_por_categoria]
    valores = [float(item[1]) for item in gastos_por_categoria]
    
    # Gastos dos últimos 6 meses
    meses = []
    gastos_mensais = []
    for i in range(5, -1, -1):
        data_ref = (mes_atual - timedelta(days=30*i)).replace(day=1)
        total = db.session.query(func.sum(Gasto.valor)).filter(
            Gasto.user_id == current_user.id,
            func.extract('year', Gasto.data) == data_ref.year,
            func.extract('month', Gasto.data) == data_ref.month
        ).scalar() or 0
        meses.append(data_ref.strftime('%m/%Y'))
        gastos_mensais.append(float(total))
    
    # Rendas dos últimos 6 meses
    rendas_mensais = []
    for i in range(5, -1, -1):
        data_ref = (mes_atual - timedelta(days=30*i)).replace(day=1)
        total = db.session.query(func.sum(Renda.valor)).filter(
            Renda.user_id == current_user.id,
            func.extract('year', Renda.data) == data_ref.year,
            func.extract('month', Renda.data) == data_ref.month
        ).scalar() or 0
        rendas_mensais.append(float(total))
    
    return jsonify({
        'gastos_por_categoria': {
            'categorias': categorias,
            'valores': valores
        },
        'evolucao_mensal': {
            'meses': meses,
            'gastos': gastos_mensais,
            'rendas': rendas_mensais
        }
    })

@app.route('/graficos')
@login_required
def graficos():
    return render_template('graficos.html')

# Inicializar banco de dados
def init_db():
    with app.app_context():
        db.create_all()

if __name__ == '__main__':
    init_db()
    app.run(debug=True)

