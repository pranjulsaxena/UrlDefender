# Phishing URL Detection 
![image](assets/image.png)
![image](assets/image_1.png)
![image](assets/image_2.png)

## Table of Content
  * [Introduction](#introduction)
  * [Installation](#installation)
  * [Directory Tree](#directory-tree)
  * [Result](#result)
  * [Conclusion](#conclusion)


## Introduction

The Internet has become an indispensable part of our life, However, It also has provided opportunities to anonymously perform malicious activities like Phishing. Phishers try to deceive their victims by social engineering or creating mockup websites to steal information such as account ID, username, password from individuals and organizations. Although many methods have been proposed to detect phishing websites, Phishers have evolved their methods to escape from these detection methods. One of the most successful methods for detecting these malicious activities is Machine Learning. This is because most Phishing attacks have some common characteristics which can be identified by machine learning methods. To see project click [here]("/").


## Installation
The Code is written in Python 3.6.10. If you don't have Python installed you can find it [here](https://www.python.org/downloads/). If you are using a lower version of Python you can upgrade using the pip package, ensuring you have the latest version of pip. To install the required packages and libraries, run this command in the project directory after [cloning](https://www.howtogeek.com/451360/how-to-clone-a-github-repository/) the repository:
```bash
pip install -r requirements.txt
```

## Directory Tree 
```
├── pickle
│   ├── model.pkl
├── static
│   ├── styles.css
├── templates
│   ├── index.html
├── Phishing URL Detection.ipynb
├── Procfile
├── README.md
├── app.py
├── feature.py
├── phishing.csv
├── requirements.txt


```

## Technologies Used

![](https://forthebadge.com/images/badges/made-with-python.svg)

[<img target="_blank" src="https://upload.wikimedia.org/wikipedia/commons/3/31/NumPy_logo_2020.svg" width=200>](https://numpy.org/doc/) [<img target="_blank" src="https://upload.wikimedia.org/wikipedia/commons/e/ed/Pandas_logo.svg" width=200>](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html)
[<img target="_blank" src="https://upload.wikimedia.org/wikipedia/commons/8/84/Matplotlib_icon.svg" width=100>](https://matplotlib.org/)
[<img target="_blank" src="https://scikit-learn.org/stable/_static/scikit-learn-logo-small.png" width=200>](https://scikit-learn.org/stable/) 
[<img target="_blank" src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcScq-xocLctL07Jy0tpR_p9w0Q42_rK1aAkNfW6sm3ucjFKWML39aaJPgdhadyCnEiK7vw&usqp=CAU" width=200>](https://flask.palletsprojects.com/en/2.0.x/) 

## Result

Accuracy of various models trained on the complete dataset for phishing detection:

| Model                    | Accuracy   | Precision  | Recall     |
|--------------------------|------------|------------|------------|
| LogisticRegression       | 0.9870     | 0.9872     | 0.9870     |
| DecisionTreeClassifier   | 0.9916     | 0.9916     | 0.9916     |
| RandomForestClassifier   | 0.9936     | 0.9936     | 0.9936     |
| XGBClassifier            | 0.9936     | 0.9936     | 0.9936     |

<br>
![image](assets/image_3.png)


## Conclusion
1. This project successfully implements a real-time lexical feature extraction system to identify phishing and malicious URLs without requiring active web scraping.
2. By utilizing a comprehensive dataset of over 450,000 URLs, the models were highly tuned for real-world robustness. 
3. Key lexical features such as URL length, presence of IP addresses, subdomain counts, and suspicious keywords proved to be strong indicators of phishing attempts.
4. The Random Forest Classifier and XGBClassifier tied for the highest performance, correctly classifying URLs with an outstanding accuracy of **99.36%**, making them highly reliable for production deployment.
