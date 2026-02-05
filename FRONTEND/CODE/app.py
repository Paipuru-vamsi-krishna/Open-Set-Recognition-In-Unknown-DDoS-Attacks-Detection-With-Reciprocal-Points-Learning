# from xmlrpc.client import _HostType
from flask import Flask,render_template,request
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,classification_report
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import PassiveAggressiveClassifier
from imblearn.over_sampling import SMOTE
import mysql.connector


mydb = mysql.connector.connect(host='localhost',user='root',password='',port='3306',database='DDOS_Attack')
cur = mydb.cursor()


app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')



@app.route('/registration',methods=['GET','POST'])
def registration():
    if request.method == "POST":
        
        name = request.form['name']
        
        email = request.form['email']
        pws = request.form['psw']
        
        cpws = request.form['cpsw']
        phone = request.form['phone']
        
        sql = "select * from user where email='%s' and password='%s'"%(email,pws)
        print('abcccccccccc')
        cur = mydb.cursor()
        cur.execute(sql)
        d = cur.fetchall()
        mydb.commit()
        print(d)
        if d !=[]:
            print('ffsfsdsdf')

            return render_template('registration.html', msg='details already exists')
        else:
            print('dgsddgsdgsg')

            sql = "INSERT INTO user(name,email,password,phone) values(%s,%s,%s,%s)"
            values = (name, email, pws,phone)
            cur.execute(sql, values)
            mydb.commit()
            cur.close()
            return render_template('login.html', msg='success')
    
    return render_template('registration.html')

@app.route('/login',methods=["POST","GET"])
def login():
    if request.method == "POST":
        email = request.form['email']
        psw = request.form['psw']
        sql = "SELECT * FROM user WHERE Email=%s and Password=%s"
        val = (email, psw)
        cur = mydb.cursor()
        cur.execute(sql, val)
        results = cur.fetchall()
        mydb.commit()
        if len(results) >= 1:
            return render_template('loginhome.html', msg='login succesful')
        else:
            return render_template('login.html', msg='Invalid Credentias')


    return render_template('login.html')

@app.route('/loginhome')
def loginhome():
    return render_template('loginhome.html')


@app.route('/load',methods=['POST','GET'])
def load():
    if request.method == "POST":
        file = request.files['file']
        print(file)
        global df
        df = pd.read_csv(file)
        print(df)
        return render_template('load.html', msg='Data Uploaded successfully')
    return render_template('load.html')


@app.route('/view')
def view():
    print(df.columns)
    df_sample = df.head(100)
    return render_template('view.html', columns=df_sample.columns.values, rows=df_sample.values.tolist())


@app.route('/preprocessing',methods=['POST','GET'])
def preprocessing():
    global x, y, x_train, x_test, y_train, y_test
    if request.method == "POST":
        size = int(request.form['split'])
        size = size / 10
        print(size)
        x = df.drop('Label', axis=1)
        y = df['Label']
        sm = SMOTE()
        xsm, ysm = sm.fit_resample(x, y)
        x_train,x_test,y_train,y_test = train_test_split(xsm, ysm, test_size=0.3, random_state=1)
        x_train = x_train[['Flow Duration', 'Total Fwd Packets', 'Fwd Packets Length Total',
       'Fwd Packet Length Max', 'Fwd Packet Length Min',
       'Fwd Packet Length Mean', 'Flow Bytes/s', 'Flow Packets/s',
       'Flow IAT Mean', 'Flow IAT Std', 'Flow IAT Max', 'Flow IAT Min',
       'Fwd IAT Total', 'Fwd IAT Mean', 'Fwd IAT Std', 'Fwd IAT Max',
       'Fwd Header Length', 'Fwd Packets/s', 'Packet Length Min',
       'Packet Length Max', 'Packet Length Mean', 'Packet Length Std',
       'Packet Length Variance', 'Avg Packet Size', 'Avg Fwd Segment Size',
       'Subflow Fwd Packets', 'Subflow Fwd Bytes', 'Init Fwd Win Bytes',
       'Fwd Act Data Packets', 'Fwd Seg Size Min']]
        
        x_test = x_test[['Flow Duration', 'Total Fwd Packets', 'Fwd Packets Length Total',
       'Fwd Packet Length Max', 'Fwd Packet Length Min',
       'Fwd Packet Length Mean', 'Flow Bytes/s', 'Flow Packets/s',
       'Flow IAT Mean', 'Flow IAT Std', 'Flow IAT Max', 'Flow IAT Min',
       'Fwd IAT Total', 'Fwd IAT Mean', 'Fwd IAT Std', 'Fwd IAT Max',
       'Fwd Header Length', 'Fwd Packets/s', 'Packet Length Min',
       'Packet Length Max', 'Packet Length Mean', 'Packet Length Std',
       'Packet Length Variance', 'Avg Packet Size', 'Avg Fwd Segment Size',
       'Subflow Fwd Packets', 'Subflow Fwd Bytes', 'Init Fwd Win Bytes',
       'Fwd Act Data Packets', 'Fwd Seg Size Min']]
        

        return render_template('preprocessing.html', msg='Data Preprocessed and It Splits Succesfully')
    return render_template('preprocessing.html')


@app.route('/model',methods=['POST','GET'])
def model():
    if request.method=='POST':

        global acc1,acc2,acc3
        models = int(request.form['algo'])
        if models==1:
            print("==")
            model = PassiveAggressiveClassifier()
            model.fit(x_train[:10000],y_train[:10000])
            y_pred = model.predict(x_train[:10000])
            acc = accuracy_score(y_train[:10000], y_pred)
            cl = classification_report(y_train[:10000], y_pred)
            acc1 = acc*100
            msg = 'Accuracy  for Passive Aggressive Classifier is ' + str(acc1) + str('%')
            return render_template('model.html',msg=msg)
            
        elif models== 2:
            print("======")
            model = RandomForestClassifier()
            model.fit(x_train[:10000],y_train[:10000])
            y_pred = model.predict(x_train[:10000])
            acc = accuracy_score(y_train[:10000], y_pred)
            cl = classification_report(y_train[:10000], y_pred)
            acc2 = acc * 100
            msg = 'Accuracy  for RandomForest Classifier is ' + str(acc2) + str('%')
            return render_template('model.html',msg=msg)

        elif models==3:
            print("===============")
            model = DecisionTreeClassifier()
            model.fit(x_train[:10000],y_train[:10000])
            y_pred = model.predict(x_train[:10000])
            acc = accuracy_score(y_train[:10000], y_pred)
            cl = classification_report(y_train[:10000], y_pred)
            acc3 = acc*100
            msg = 'Accuracy  for Decision Tree Classifier is ' + str(acc3) + str('%')
            return render_template('model.html',msg=msg)

        return render_template('model.html',msg=msg,msg1=cl)

    return render_template('model.html')
@app.route('/prediction',methods=['POST','GET'])
def prediction():
    print('111111')
    if  request.method == 'POST':
        print('2222')
        f1 = request.form['f1']
        f2 = request.form['f2']
        f3 = request.form['f3']
        f4 = request.form['f4']
        f5 = request.form['f5']
        f6 = request.form['f6']
        f7 = request.form['f7']
        f8 = request.form['f8']
        f9 = request.form['f9']
        f10 = request.form['f10']
        f11 = request.form['f11']
        f12 = request.form['f12']
        f13 = request.form['f13']
        f14 = request.form['f14']
        f15 = request.form['f15']
        f16 = request.form['f16']
        f17 = request.form['f17']
        f18 = request.form['f18']
        f19 = request.form['f19']
        f20 = request.form['f20']
        f21 = request.form['f21']
        f22 = request.form['f22']
        f23 = request.form['f23']
        f24 = request.form['f24']
        f25 = request.form['f25']
        f26 = request.form['f26']
        f27 = request.form['f27']
        f28 = request.form['f28']
        f29 = request.form['f29']
        f30 = request.form['f30']

        m = [f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,
             f17,f18,f19,f20,f21,f22,f23,f24,f25,f26,f27,f28,f29,f30]
        model = RandomForestClassifier()
        model.fit(x_train,y_train)
        result = model.predict([m])
        msg = f"Unknown DDoS Attacks is {result}"
  
        return render_template('prediction.html',msg=msg)
    return render_template('prediction.html')

@app.route('/graph')
def graph():

    i = [acc1,acc2,acc3]
    return render_template('graph.html',i=i)


if __name__=="__main__":
    app.run(debug=True)
    
    