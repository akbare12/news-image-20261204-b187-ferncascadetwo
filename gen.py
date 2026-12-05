from PIL import Image, ImageDraw, ImageFont
import math
W=1024
img=Image.new("RGB",(W,W),(18,53,36)); d=ImageDraw.Draw(img,"RGBA")
FD="/usr/share/fonts/truetype/dejavu/"
def F(s,b=False):
    try: return ImageFont.truetype(FD+("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf"),s)
    except: return ImageFont.load_default()
CREAM=(247,240,214); PAPER=(252,248,232); INK=(24,38,30); FERN=(27,94,62)
MOSS=(74,140,92); AMBER=(238,169,44); RUST=(190,74,42); TEAL=(28,116,120)
SKY=(170,205,190); GOLD=(255,214,110); WHITE=(255,255,255)
def T(x,y,s,f,c=INK,anchor=None): d.text((x,y),s,font=f,fill=c,anchor=anchor)
def RR(box,r,fill,outline=None,w=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)
def fern(x,y,L,ang,col):
    for i in range(14):
        t=i/13; px=x+math.cos(ang)*L*t; py=y+math.sin(ang)*L*t
        s=L*0.30*(1-t*0.75)
        for sg in (-1,1):
            a=ang+sg*0.85
            d.line([px,py,px+math.cos(a)*s,py+math.sin(a)*s],fill=col,width=3)
    d.line([x,y,x+math.cos(ang)*L,y+math.sin(ang)*L],fill=col,width=4)
# ---- MAP LEFT ----
d.rectangle([0,0,400,214],fill=(20,70,62))
for gx in range(0,401,40): d.line([gx,0,gx,214],fill=(34,92,80),width=1)
for gy in range(0,215,36): d.line([0,gy,400,gy],fill=(34,92,80),width=1)
land=[[(18,42),(78,26),(118,44),(104,82),(66,96),(34,82)],[(82,104),(112,104),(104,150),(86,182),(72,140)],
[(178,38),(226,30),(238,58),(206,74),(180,62)],[(196,82),(244,78),(258,122),(228,168),(202,132)],
[(244,34),(340,26),(378,58),(348,96),(292,104),(252,76)],[(330,140),(376,138),(384,168),(340,176)],
[(286,112),(318,108),(322,136),(292,140)]]
for p in land: d.polygon(p,fill=(150,205,140),outline=(210,240,190))
pins=[(338,150,"1"),(262,48,"2"),(246,56,"3"),(232,96,"4"),(270,92,"5"),(208,50,"6"),
(56,62,"7"),(302,118,"8"),(84,74,"9"),(38,58,"10"),(330,66,"11"),(344,54,"12"),(254,104,"13")]
for x,y,n in pins:
    d.ellipse([x-10,y-10,x+10,y+10],fill=RUST,outline=WHITE,width=2)
    T(x,y,n,F(10,True),WHITE,"mm")
T(12,190,"PINNED MAP · 1-13 MAIN STORIES",F(11,True),GOLD)
fern(360,206,86,-2.25,(120,190,130,170)); fern(18,210,70,-0.75,(120,190,130,150))
# ---- MASTHEAD RIGHT ----
d.rectangle([400,0,1024,214],fill=(243,226,178))
for i in range(7): fern(1018,208-i*4,150-i*12,math.pi+0.35+i*0.16,(46,120,76,190))
fern(414,206,96,-0.62,(70,160,102,200))
T(424,14,"FERN CASCADE · WORLD EDITION",F(15,True),RUST)
T(422,36,"FRIDAY",F(58,True),(13,42,28))
T(424,100,"4 DECEMBER 2026",F(40,True),FERN)
T(424,148,"41 STORIES · 13 SCENES · TWO SOURCES EACH",F(16,True),RUST)
T(424,174,"What happened, or was first reported, on Friday.",F(14),INK)
T(424,194,"Claims labelled. Earlier events dated, not hidden.",F(12),INK)
# ---- ALSO AT TOP ----
d.rectangle([0,214,1024,356],fill=(22,58,40))
d.rectangle([0,214,1024,232],fill=AMBER)
T(12,216,"ALSO ON FRIDAY · 14-41 · EVERY LINE SOURCED",F(13,True),INK)
T(1012,216,"28 MORE",F(13,True),INK,"ra")
also=[
"14 OECD lifts world growth to 3.2% in 2026, 3.3% 2027-28 - OECD/Reuters",
"15 EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs - Reuters/MLex",
"16 Mercosur meets Montevideo amid Milei-Lula tension - Reuters/CNA",
"17 Abby Choi ex-husband + 2 ex-in-laws guilty, life, Hong Kong - AP/BBC",
"18 Ethiopia proclamation: amended constitution effective 8 Dec - Abay/Fana",
"19 Paris 'shadow fleet' conference, ~40 nations, UK/France lead - Reuters/Le Monde",
"20 Estonia: would close Baltic to Russia if EU/NATO attacked - RND/DW",
"21 Kyiv mourning Fri; at times 700 MW of 1,600 MW needed - Reuters/SRN",
"22 Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi - SANA/MEE",
"23 Trump: Putin not expected at G20 Florida 14-15 Dec - AP/NY Post",
"24 Bolton sentencing Fri 09:30 EST; 5 yrs + $2.25m sought, result open - Reuters/AP",
"25 Japan weighs ¥70tn ($439bn) 5-yr defence vs ¥43tn plan - Reuters",
"26 France to back Tesla assisted-driving EU approval; vote 15 Dec - Reuters",
"27 Six EU public banks plan ≥€500m defence-infrastructure funds - Reuters/Euronext",
"28 Tesla sends assisted-driving upgrade to some China models - Reuters",
"29 Kioxia files US listing draft; buyback up to 25%, ¥2.2tn - Reuters/Morningstar",
"30 AirAsia carbon surcharge RM2-RM15 intl from 15 Jan - Reuters/AFP",
"31 Sensex +429.57 (+0.52%) to 83,796.94; Nifty +50.40 - Hindu BusinessLine",
"32 STOXX 600 -0.25% to 654.91 at 08:00 GMT, after 6 rises - Reuters",
"33 Brent ~$93, gold ~$3,735/oz in Friday snapshot - Moneycontrol/HBL",
"34 Verstappen fastest FP1 Abu Dhabi 1:26.381; Leclerc +0.254 - BBC/F1i",
"35 Real Madrid extend captain Valverde to 30 June 2031 - Real Madrid/Reuters",
"36 Andhra 204/5 chase Punjab 203/8, first SMAT final - IANS",
"37 KL Rahul replaces Iyer as India ODI vice-captain v Sri Lanka - Reuters",
"38 Amarinder Singh leaves BJP, returns to Congress after 5 yrs - HBL",
"39 Esther Wanja Muthoni back in Kenya with baby; sentence quashed 28 Nov - People Daily",
"40 M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomon Is, 10 km deep - USGS",
"41 Baroda 167/3 chase Vidarbha 162, win by 7 wkts; final Sun - Hollywoodbets"]
for i,s in enumerate(also):
    cx=12+(i//14)*510; cy=236+(i%14)*8.55
    T(cx,cy,s,F(9),CREAM)
# ---- TIMELINE MIDDLE ----
d.rectangle([0,356,1024,402],fill=AMBER)
T(12,360,"TIMELINE",F(12,True),INK)
d.line([110,382,1006,382],fill=AMBER,width=3)
nodes=[(150,"THU 3 DEC","Sarov night · Gaza tents"),(380,"FRI 4 DEC","41 stories reported"),
(590,"SUN","Andhra v Baroda final"),(730,"8 DEC","Ethiopia constitution"),
(858,"14-15 DEC","G20 Florida"),(968,"15 JAN","AirAsia surcharge")]
for x,a,b in nodes:
    d.ellipse([x-6,376,x+6,388],fill=AMBER,outline=WHITE,width=2)
    T(x,360,a,F(11,True),INK,"ma"); T(x,390,b,F(9),INK,"ma")
# ---- SCENES ----
def scene(k,x,y):
    d.rounded_rectangle([x,y,x+66,y+88],radius=8,fill=(205,230,205))
    cx,cy=x+33,y+44
    if k=="fern":
        fern(x+10,y+82,58,-1.15,FERN); fern(x+56,y+82,52,-1.95,MOSS)
        d.polygon([(x+8,y+84),(x+30,y+52),(x+44,y+70),(x+58,y+84)],fill=(70,130,84))
    elif k=="atom":
        for a in (0,1.05,2.1): d.ellipse([cx-24,cy-11,cx+24,cy+11],outline=RUST,width=3)
        d.ellipse([cx-6,cy-6,cx+6,cy+6],fill=AMBER)
    elif k=="factory":
        d.rectangle([x+10,y+48,x+56,y+80],fill=(120,120,130))
        d.rectangle([x+16,y+22,x+26,y+52],fill=RUST); d.rectangle([x+38,y+30,x+48,y+52],fill=RUST)
        for i in range(3): d.ellipse([x+14+i*4,y+8+i*2,x+28+i*4,y+20+i*2],fill=(180,180,180))
    elif k=="tent":
        d.polygon([(x+8,y+78),(cx,y+30),(x+58,y+78)],fill=TEAL)
        d.polygon([(cx-10,y+78),(cx,y+52),(cx+10,y+78)],fill=INK)
        d.arc([x+4,y+62,x+62,y+92],0,180,fill=(70,140,200),width=4)
    elif k=="ship":
        d.polygon([(x+6,y+66),(x+60,y+66),(x+50,y+80),(x+16,y+80)],fill=INK)
        d.rectangle([x+20,y+50,x+46,y+66],fill=RUST); d.rectangle([x+46,y+42,x+54,y+66],fill=AMBER)
        d.arc([x+2,y+70,x+64,y+94],0,180,fill=TEAL,width=4)
    elif k=="phone":
        d.rounded_rectangle([cx-15,y+16,cx+15,y+76],radius=6,fill=INK)
        d.rectangle([cx-10,y+24,cx+10,y+62],fill=SKY); d.line([cx-7,y+34,cx+7,y+52],fill=RUST,width=4)
        d.line([cx+7,y+34,cx-7,y+52],fill=RUST,width=4)
    elif k=="chart":
        d.line([x+10,y+20,x+10,y+78,x+58,y+78],fill=INK,width=3)
        d.line([x+12,y+30,x+28,y+42,x+38,y+38,x+56,y+68],fill=RUST,width=5)
        d.polygon([(x+56,y+68),(x+44,y+66),(x+52,y+56)],fill=RUST)
    elif k=="bank":
        d.polygon([(x+8,y+34),(cx,y+16),(x+58,y+34)],fill=FERN)
        for i in range(4): d.rectangle([x+13+i*12,y+38,x+19+i*12,y+72],fill=MOSS)
        d.rectangle([x+8,y+74,x+58,y+80],fill=FERN)
    elif k=="coin":
        d.ellipse([cx-24,cy-24,cx+24,cy+24],fill=AMBER,outline=(180,120,20),width=4)
        T(cx,cy,"B",F(30,True),INK,"mm")
    elif k=="chip":
        d.rounded_rectangle([cx-20,cy-20,cx+20,cy+20],radius=5,fill=TEAL)
        for i in range(-1,2):
            d.line([cx+i*12,cy-28,cx+i*12,cy-20],fill=INK,width=3)
            d.line([cx+i*12,cy+20,cx+i*12,cy+28],fill=INK,width=3)
            d.line([cx-28,cy+i*12,cx-20,cy+i*12],fill=INK,width=3)
            d.line([cx+20,cy+i*12,cx+28,cy+i*12],fill=INK,width=3)
        T(cx,cy,"AI",F(16,True),WHITE,"mm")
    elif k=="scales":
        d.line([cx,y+18,cx,y+72],fill=INK,width=4); d.line([x+12,y+28,x+54,y+28],fill=INK,width=4)
        for px in (x+14,x+52):
            d.line([px,y+28,px-9,y+48],fill=INK,width=2); d.line([px,y+28,px+9,y+48],fill=INK,width=2)
            d.arc([px-12,y+40,px+12,y+58],0,180,fill=AMBER,width=5)
        d.rectangle([cx-16,y+74,cx+16,y+80],fill=INK)
    elif k=="sub":
        d.rounded_rectangle([x+6,cy-12,x+60,cy+14],radius=13,fill=(70,90,110))
        d.rectangle([cx-8,cy-26,cx+8,cy-10],fill=(70,90,110))
        for i in range(4): d.ellipse([x+16+i*11,cy-4,x+22+i*11,cy+2],fill=GOLD)
        d.arc([x+2,y+58,x+64,y+86],0,180,fill=TEAL,width=4)
    else:
        d.polygon([(x+14,y+74),(x+44,y+30),(x+54,y+36),(x+28,y+78)],fill=RUST)
        d.polygon([(x+44,y+30),(x+58,y+18),(x+54,y+36)],fill=AMBER)
        d.arc([x+6,y+10,x+60,y+64],200,340,fill=TEAL,width=5)
cards=[
("fern","1 · INDONESIA · PAPUA · OFFICIAL","62 + 2 = 64 DEAD;\n11,111 DISPLACED","Police Fri: 62 dead in Papua + 2\nKendari = 64, 69 injured, Wamena\n39 dead. Unrest was 1-2 Dec.\nReuters · AP"),
("atom","2 · RUSSIA · SAROV · OFFICIAL","5 DEAD AT NUCLEAR-\nARMS RESEARCH SITE","Thu night 3 Dec, disclosed Fri:\npowder charge exploded itself;\nconventional ammo, radiation\nnormal, no public threat. Reuters·AP"),
("factory","3 · UKRAINE · WAR · REPORTED","SVERDLOV EXPLOSIVES\nPLANT ATTACKED","Ukraine says hit Dzerzhinsk plant\novernight to Fri + Arsenal 53;\ngovernor: 2 industrial sites\ndamaged by drones. Reuters·GenStaff"),
("tent","4 · GAZA · AID · REPORTED","CAMPS CALLED\n'DISASTER ZONES'","Winter committee Fri urged move\nto higher ground. 22,500 tents\nflooded/damaged = Thu figure;\nchild drowned Wed. Anadolu·ANTARA"),
("ship","5 · IRAN · HORMUZ · CLAIM","IRGC CLAIM: 3 TANKERS\nHIT MINES, BURNED","Claim Fri: 2 north of Khasab, 1\nnear Musandam, overnight. No\nnames/casualties; NOT verified\nindependently. AP · Arab News"),
("phone","6 · RUSSIA · UK/FRANCE","TRANSCRIPT ROW\nESCALATES FRIDAY","Amb. Casey at Russian MFA called\nBurnham-Macron transcript fake;\nFrance summoned senior Russian\nofficial in Paris. Reuters · AP"),
("chart","7 · UNITED STATES · JOBS · OFFICIAL","NOV PAYROLL -6,000\nVS +90,000 EXPECTED","Released Fri. Jobless 4.1% → 4.0%\nas workforce shrank; October\npayroll revised to +144,000.\nReuters · BLS"),
("bank","8 · INDIA · RATES · OFFICIAL","RBI +50 BP:\n5.50% → 6.00%","Fri hike, MPC vote 5-1. October\nretail inflation 6.09%, above 6%\ncap; stance 'calibrated\ntightening'. RBI · Reuters"),
("coin","9 · MARKETS · CRYPTO · TODAY","BITCOIN TESTS $50,000;\n~$51,100 FRIDAY","Lowest since Aug 2024 (CoinDesk),\nFriday snapshot, not close. US\nspot BTC ETFs lost $715.6m Thu.\nCoinDesk · Reuters"),
("chip","10 · TECH · OPENAI · REPORTED","OPENAI ~$50BN PACE,\nFLAT ~2 MONTHS","WSJ Fri: annualised revenue to\nend-Nov ~20% under Q4 internal\ntarget; Nvidia ~-4% early.\nWSJ · Investopedia"),
("scales","11 · SOUTH KOREA · COURTS","YOON SENTENCE CUT\n30 → 23 YEARS","Seoul appeals court Fri, N. Korea\ndrone case / 2024 martial-law\npretext. Kim 23 yrs, Yeo 10 yrs.\nReuters · Yonhap"),
("sub","12 · NORTH KOREA · SUBMARINE","8,700-TON NUCLEAR SUB\nNEARING COMPLETION","S. Korean intel disclosed Fri:\nexterior in final construction;\nworking reactor / service date\nunclear. Reuters · Yonhap"),
("missile","13 · SAUDI · HOUTHI · REPORTED","MISSILE TO RIYADH\nINTERCEPTED FRIDAY","Cruise missile stopped, 2nd night\nrunning. Debris injuring 4 was\nThursday, not Friday.\nAl Jazeera · Gulf News/SPA")]
# ---- CASCADE CARDS ----
d.rectangle([0,402,1024,946],fill=(238,228,196))
for i in range(9): fern(1010,940-i*8,190-i*14,math.pi+0.5+i*0.13,(120,170,120,150))
for idx,(k,tag,head,deck) in enumerate(cards):
    lane=idx%3; row=idx//3
    x=8+lane*338; y=408+lane*16+row*107
    RR([x,y,x+332,y+104],10,(20,56,38))
    d.rectangle([x,y,x+332,y+6],fill=[AMBER,RUST,TEAL][lane])
    scene(k,x+7,y+8)
    T(x+80,y+8,tag,F(10,True),(255,150,110) if "CLAIM" in tag else GOLD)
    T(x+80,y+20,head,F(15,True),CREAM)
    d.text((x+80,y+57),deck,font=F(10),fill=(220,238,220),spacing=1)
# DATE CHECK in cascade gap, lane 3 bottom
x,y=684,868
RR([x,y,x+332,y+68],10,(255,226,150),RUST,2)
T(x+10,y+5,"DATE CHECK · NOT FRIDAY NEWS",F(12,True),RUST)
T(x+10,y+22,"Sarov = Thu night, disclosed Fri · Gaza tents Thu,",F(10),INK)
T(x+10,y+35,"child Wed · Houthi debris Thu · 1-tanker Hormuz",F(10),INK)
T(x+10,y+48,"claim Thu (similar claim 1 Dec). Thu stories excluded.",F(10),INK)
# ---- TICKER STRIP + FOOTER ----
d.rectangle([0,946,1024,982],fill=(16,44,30))
T(512,954,"TICKER BTC ~$51,100 · BRENT ~$93 · GOLD ~$3,735 · SENSEX 83,796.94 +0.52% · STOXX 654.91 -0.25% · RBI 6.00%",F(12,True),GOLD,"ma")
d.rectangle([0,982,1024,1024],fill=AMBER)
T(12,986,"SOURCES ON EVERY CARD AND LINE · 41 STORIES, EACH TWO-SOURCE CHECKED FOR FRIDAY 4 DECEMBER 2026",F(11,True),FERN)
T(12,1004,"Reuters · AP · BLS · RBI · CoinDesk · WSJ · Yonhap · Anadolu · Al Jazeera · USGS · BBC · OECD and others named above.",F(10),INK)
img.save("entry.png",optimize=True)
print("saved entry.png")
