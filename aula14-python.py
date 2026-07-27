L=Exception
F=input
E=print
from selenium import webdriver as Q
from selenium.webdriver.common.by import By as B
from selenium.webdriver.chrome.options import Options as R
from selenium.webdriver.support.ui import WebDriverWait as S
from selenium.webdriver.support import expected_conditions as C
from datetime import datetime as D
import time,sys,os,getpass as A
def T():os.system('rundll32.exe user32.dll,LockWorkStation')
def G(usuario,senha):
	while True:
		I=F('C: ')
		try:
			A,B=I.lower().split('h');A=int(A);B=int(B);G=D.now();C=G.replace(hour=A,minute=B,second=0,microsecond=0)
			if C<=G:E('⛔ O horário informado já passou. O script não será executado.');sys.exit()
			E(f"⏳ Aguardando até {C.strftime("%H:%M")}...")
			while D.now()<C:time.sleep(5)
			E('🚀 Executando!');H(usuario,senha);break
		except:E('❌ Algo deu errado')
def H(usuario,senha):
	P='consulta';K='frame';G=None;M=R();M.add_experimental_option('detach',True);A=Q.Chrome(options=M);A.maximize_window();A.get('https://pontonet.anm.gov.br/');D=S(A,15);D.until(C.presence_of_element_located((B.TAG_NAME,K)));H=A.find_elements(B.TAG_NAME,K);I=G
	for F in H:
		A.switch_to.default_content();A.switch_to.frame(F)
		if'Registrar Horário'in A.page_source:I=F;break
	if I is G:raise L("Não encontrou 'Registrar Horário'")
	A.switch_to.default_content();A.switch_to.frame(I);D.until(C.element_to_be_clickable((B.XPATH,"//a[contains(text(),'Registrar Horário')]"))).click();A.switch_to.default_content();H=A.find_elements(B.TAG_NAME,K);J=G
	for F in H:
		A.switch_to.default_content();A.switch_to.frame(F)
		if P in A.page_source:J=F;break
	if J is G:raise L("Não encontrou o campo 'consulta'")
	A.switch_to.default_content();A.switch_to.frame(J);N=D.until(C.presence_of_element_located((B.NAME,P)));N.clear();N.send_keys(usuario);U=D.until(C.element_to_be_clickable((B.NAME,'Consultar')));U.click();O=D.until(C.presence_of_element_located((B.NAME,'senha')));O.clear();O.send_keys(senha);V=D.until(C.element_to_be_clickable((B.NAME,'OK')));V.click();E('✅ Fluxo executado com sucesso!');T()
if __name__=='__main__':I=F('a: ');J=A.getpass('b: ');G(I,J)