#!/usr/bin/env python3
"""पोथी ऐप: app.html + शिव पुराण पृष्ठ का सुरक्षा-शीर्ष → granthalaya/pothi/"""
import sys,os,shutil,re
G=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
ref=open(G+'/granthalaya/shiv-puran/index.html',encoding='utf-8').read()
head=ref[:ref.find('<title>')]
app=open(H+'/app.html',encoding='utf-8').read()
os.makedirs(G+'/granthalaya/pothi',exist_ok=True)
open(G+'/granthalaya/pothi/index.html','w',encoding='utf-8').write(head+app)
shutil.copy(H+'/dakshin_stotra.json',G+'/granthalaya/pothi/stotra.json')
print('pothi ok',len(head+app))
