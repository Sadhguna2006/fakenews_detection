from django.shortcuts import render,redirect
from django.contrib.auth.models import User,auth
from django.contrib import messages
from django.http import HttpResponseRedirect

# Create your views here.
def index(request):
    return render(request,"index1.html")

def register(request):
    if request.method=="POST":
        f=request.POST['first']
        l=request.POST['last']
        u=request.POST['uname']
        e=request.POST['email']
        p=request.POST['pw']
        c=request.POST['cpw']
        if p==c:
            if User.objects.filter(email=e).exists(): #user if readymade data set
                messages.info(request,"Email exists")
                return render(request,"register.html")
            elif User.objects.filter(username=u).exists():
                messages.info(request,"Username Available")
                return render(request,"register.html")
            else:
                #user=User.objects.create_user(first_name=f,last_name=l,email=e,username=u,password=p)
                #user.save()
                r=User.objects.create_user(first_name=f,last_name=l,email=e,username=u,password=p)
                return HttpResponseRedirect('login')
        else:
            messages.info(request,"password not matching")
            return render(request,"register.html")                    
    else:
       return render(request,"register.html")
    return render(request,"register.html")

       

def login(request):
    if request.method=="POST":
        u=request.POST['uname']
        p=request.POST['pw']
        
        user=auth.authenticate(username=u,password=p)
        if user is not None:
            auth.login(request,user)
            return HttpResponseRedirect('fakenews')
        else:
            messages.info(request,"Invalid Credentials")
            return render(request,"login.html")        
    return render(request,"login.html")

def fakenews(request):
    return render(request,"fakenews.html")

def predict(request):
    if request.method=="POST":
        news_data=request.POST['message']
        import pandas as pd 
        import matplotlib.pyplot as plt 
        import numpy as np 
        import tensorflow as tf 
        import re 
        from tensorflow.keras.preprocessing.text import Tokenizer
        import tensorflow as tf
        from sklearn.metrics import accuracy_score
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
        import seaborn as sns 
        plt.style.use('ggplot')
        fake_df = pd.read_csv(r'static/Fake.csv')
        real_df = pd.read_csv('static/True.csv')
        print(fake_df.isnull().sum())
        print(real_df.isnull().sum())
        print(fake_df.subject.unique())
        print(real_df.subject.unique())
        fake_df.drop(['date', 'subject'], axis=1, inplace=True)
        real_df.drop(['date', 'subject'], axis=1, inplace=True)
        fake_df['class'] = 0 
        real_df['class'] = 1
        plt.figure(figsize=(10, 5))
        plt.bar('Fake News', len(fake_df), color='orange')
        plt.bar('Real News', len(real_df), color='green')
        plt.title('Distribution of Fake News and Real News', size=15)
        plt.xlabel('News Type', size=15)
        plt.ylabel('# of News Articles', size=15)


        total_len = len(fake_df) + len(real_df)
        plt.figure(figsize=(10, 5))
        plt.bar('Fake News', len(fake_df) / total_len, color='orange')
        plt.bar('Real News', len(real_df) / total_len, color='green')
        plt.title('Distribution of Fake News and Real News', size=15)
        plt.xlabel('News Type', size=15)
        plt.ylabel('Proportion of News Articles', size=15)
        print('Difference in news articles:',len(fake_df)-len(real_df))
        news_df = pd.concat([fake_df, real_df], ignore_index=True, sort=False)
        print(news_df)
        news_df['text'] = news_df['title'] + news_df['text']
        news_df.drop('title', axis=1, inplace=True)
        features = news_df['text']
        targets = news_df['class']

        X_train, X_test, y_train, y_test = train_test_split(features, targets, test_size=0.20, random_state=18)
        def normalize(data):
            normalized = []
            for i in data:
                i = i.lower()
                # get rid of urls
                i = re.sub('https?://\S+|www\.\S+', '', i)
                # get rid of non words and extra spaces
                i = re.sub('\\W', ' ', i)
                i = re.sub('\n', '', i)
                i = re.sub(' +', ' ', i)
                i = re.sub('^ ', '', i)
                i = re.sub(' $', '', i)
                normalized.append(i)
            return normalized

        X_train = normalize(X_train)
        X_test = normalize(X_test)
        a=["Donald Trump just couldn t wish all Americans a Happy New Year and leave it at that. Instead, he had to give a shout out to his enemies, haters and  the very dishonest fake news media.  The former reality show star had just one job to do and he couldn t do it. As our Country rapidly grows stronger and smarter, I want to wish all of my friends, supporters, enemies, haters, and even the very dishonest Fake News Media, a Happy and Healthy New Year,  President Angry Pants tweeted.  2018 will be a great year for America! As our Country rapidly grows stronger and smarter, I want to wish all of my friends, supporters, enemies, haters, and even the very dishonest Fake News Media, a Happy and Healthy New Year. 2018 will be a great year for America!  Donald J. Trump (@realDonaldTrump) December 31, 2017Trump s tweet went down about as welll as you d expect.What kind of president sends a New Year s greeting like this despicable, petty, infantile gibberish? Only Trump! His lack of decency won t even allow him to rise above the gutter long enough to wish the American citizens a happy new year!  Bishop Talbert Swan (@TalbertSwan) December 31, 2017no one likes you  Calvin (@calvinstowell) December 31, 2017Your impeachment would make 2018 a great year for America, but I ll also accept regaining control of Congress.  Miranda Yaver (@mirandayaver) December 31, 2017Do you hear yourself talk? When you have to include that many people that hate you you have to wonder? Why do the they all hate me?  Alan Sandoval (@AlanSandoval13) December 31, 2017Who uses the word Haters in a New Years wish??  Marlene (@marlene399) December 31, 2017You can t just say happy new year?  Koren pollitt (@Korencarpenter) December 31, 2017Here s Trump s New Year s Eve tweet from 2016.Happy New Year to all, including to my many enemies and those who have fought me and lost so badly they just don t know what to do. Love!  Donald J. Trump (@realDonaldTrump) December 31, 2016This is nothing new for Trump. He s been doing this for years.Trump has directed messages to his  enemies  and  haters  for New Year s, Easter, Thanksgiving, and the anniversary of 9/11. pic.twitter.com/4FPAe2KypA  Daniel Dale (@ddale8) December 31, 2017Trump s holiday tweets are clearly not presidential.How long did he work at Hallmark before becoming President?  Steven Goodine (@SGoodine) December 31, 2017He s always been like this . . . the only difference is that in the last few years, his filter has been breaking down.  Roy Schulze (@thbthttt) December 31, 2017Who, apart from a teenager uses the term haters?  Wendy (@WendyWhistles) December 31, 2017he s a fucking 5 year old  Who Knows (@rainyday80) December 31, 2017So, to all the people who voted for this a hole thinking he would change once he got into power, you were wrong! 70-year-old men don t change and now he s a year older.Photo by Andrew Burton/Getty Images."]
        x_test=normalize(news_data)
        max_vocab = 10000
        tokenizer = Tokenizer(num_words=max_vocab)
        tokenizer.fit_on_texts(X_train)
        X_train = tokenizer.texts_to_sequences(X_train)
        X_test = tokenizer.texts_to_sequences(X_test)
        x_test=tokenizer.texts_to_sequences(x_test)
        X_train = tf.keras.preprocessing.sequence.pad_sequences(X_train, padding='post', maxlen=256)
        X_test = tf.keras.preprocessing.sequence.pad_sequences(X_test, padding='post', maxlen=256)
        x_test = tf.keras.preprocessing.sequence.pad_sequences(x_test, padding='post', maxlen=256)
        model = tf.keras.Sequential([
        tf.keras.layers.Embedding(max_vocab, 128),
        tf.keras.layers.Bidirectional(tf.keras.layers.LSTM(64,  return_sequences=True)),
        tf.keras.layers.Bidirectional(tf.keras.layers.LSTM(16)),
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(1)
        ])

        model.summary()
        early_stop = tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=1, restore_best_weights=True)
        model.compile(loss=tf.keras.losses.BinaryCrossentropy(from_logits=True),
                    optimizer=tf.keras.optimizers.Adam(1e-4),
                    metrics=['accuracy'])

        history = model.fit(X_train, y_train, epochs=2,validation_split=0.1, batch_size=30, shuffle=True, callbacks=[early_stop])
        history_dict = history.history

        acc = history_dict['accuracy']
        val_acc = history_dict['val_accuracy']
        loss = history_dict['loss']
        val_loss = history_dict['val_loss']
        epochs = history.epoch

        plt.figure(figsize=(12,9))
        plt.plot(epochs, loss, 'r', label='Training loss')
        plt.plot(epochs, val_loss, 'b', label='Validation loss')
        plt.title('Training and validation loss', size=20)
        plt.xlabel('Epochs', size=20)
        plt.ylabel('Loss', size=20)
        plt.legend(prop={'size': 20})
        plt.show()

        plt.figure(figsize=(12,9))
        plt.plot(epochs, acc, 'g', label='Training acc')
        plt.plot(epochs, val_acc, 'b', label='Validation acc')
        plt.title('Training and validation accuracy', size=20)
        plt.xlabel('Epochs', size=20)
        plt.ylabel('Accuracy', size=20)
        plt.legend(prop={'size': 20})
        plt.ylim((0.5,1))
        plt.show()
        model.evaluate(X_test, y_test)
        news=model.predict(x_test)
        print(news)
        #pred_input=normalize(news_data)
        #news=model.predict(pred_input)
        binary_predictions1 = []

        for i in news:
            if i >= 0.5:
                #binary_predictions1.append(1)
                binary_predictions1="Fake"
            else:
                #binary_predictions1.append(0) 
                binary_predictions1="True"
        print(binary_predictions1)
        pred = model.predict(X_test)

        binary_predictions = []

        for i in pred:
            if i >= 0.5:
                binary_predictions.append(1)
            else:
                binary_predictions.append(0) 
        print('Accuracy on testing set:', accuracy_score(binary_predictions, y_test))
        print('Precision on testing set:', precision_score(binary_predictions, y_test))
        print('Recall on testing set:', recall_score(binary_predictions, y_test))
        return render(request,"predict.html",{'news':binary_predictions1})
    return render(request,"fakenews.html")

def logout(request):
    auth.logout(request)
    return redirect('/')