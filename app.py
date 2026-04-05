from flask import Flask,render_template,request,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///activities.db'
db = SQLAlchemy(app)
class Activity(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    day=db.Column(db.String,nullable=False)
    description=db.Column(db.String,nullable=False)
with app.app_context():
    db.create_all()


days=['monday','tuesday','wednesday','thursday', 'friday' ,'saturday' ,'sunday']
activities = []
@app.route('/')
def home():
    all_activities = Activity.query.all()

    return render_template('home.html', activities=all_activities)
@app.route('/add',methods=['GET','POST'])
def add_activity():
    if request.method == 'POST':
        new_activity = Activity(day=request.form['day'],description=request.form['description'])
        db.session.add(new_activity)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('add.html', days=days)
@app.route('/delete/<int:id>')
def delete_activity(id):
    activity = Activity.query.get_or_404(id)
    db.session.delete(activity)
    db.session.commit()
    return redirect (url_for('home'))
@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit_activity(id):
    activity = Activity.query.get_or_404(id)
    if request.method == 'POST':
        activity.day=request.form['day']
        activity.description=request.form['description']
        db.session.commit()
        return redirect (url_for('home'))
    return render_template('edit.html', activity=activity, days=days)

    

if  __name__ =='__main__':
    app.run(debug=True)
