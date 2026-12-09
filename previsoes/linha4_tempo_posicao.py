import math
blocos=["0-15","16-30","31-45+","46-60","61-75","76-90+"]
base=[0.13,0.15,0.18,0.16,0.17,0.21]          # parte dos gols por bloco (média geral, aprox.)
fat ={"0-15":0.90,"16-30":1.00,"31-45+":1.00,"46-60":1.00,"61-75":1.05,"76-90+":1.10}
aj=[b*fat[k] for b,k in zip(base,blocos)]; s=sum(aj); aj=[a/s for a in aj]
lam=2.6   # gols esperados no jogo: Palmeiras 1.5 + Sundowns 1.1
print("bloco  peso%  gols_esp  P(gol no bloco)%")
for k,a in zip(blocos,aj):
    l=lam*a; print(f"{k:7}{a*100:5.1f}  {l:6.2f}   {100*(1-math.exp(-l)):5.1f}")
l1=lam*sum(aj[:3]); l2=lam*sum(aj[3:])
print(f"1T: {100*sum(aj[:3]):.0f}% dos gols | 2T: {100*sum(aj[3:]):.0f}%")
l35=lam*(aj[0]+aj[1]+aj[2]*(5/15))
print(f"P(1o gol antes dos 35') = {100*(1-math.exp(-l35)):.0f}%")
print(f"P(0x0 no tempo normal) = {100*math.exp(-lam):.0f}%")
emp=0.27; print(f"P(prorrogação)={emp*100:.0f}%  P(pênaltis)={emp*0.5*100:.0f}%")
pos={"centroavante":0.36,"ponta/meia ofensivo":0.30,"volante/meia central":0.14,"zagueiro/lateral (bola parada)":0.16,"gol contra":0.04}
print("Gols do Palmeiras por posição:");[print(f"  {k}: {v*100:.0f}%") for k,v in pos.items()]
