import json
from wk import MINT, CORAL, GREEN, CYAN, CREAM, RED, YEL
C="clips3/"
def cl(f,s=0,l=10,vf="eq=brightness=-0.1"): return [C+f,s,l,vf]
specs=[]
# Mon 11/23 6pm: thank-you text (chat, lofi variant)
specs.append(dict(name="w5-thanks",style="chat",dur=17,music=["lofi",4,1.08,172],clips={"a":cl("pumpkin.mp4",0,9,"eq=brightness=-0.25")},
 opt={"who":"Lisa (every other Thursday)","msgs":[["r","Happy Thanksgiving week, Lisa! Thank you for trusting me with your home this year. It means a lot to my small business.",-0.3],
        ["l","Aww thank you! We love having you.",4.6],["r","If a friend ever needs help before the holidays, feel free to pass along my number!",7.4]]},
 scenes=[[0,4.6,["SEND THIS THANKSGIVING WEEK"]],[4.6,9.5,["A real thank-you, no sales pitch"]],[9.5,13.5,["Thankful clients send referrals"]],[13.5,17,["Save this · Follow for more scripts"]]],
 cover=dict(lines=["Send this to every client Thanksgiving week"],frame=40)))
# Tue 11/24 6pm: fill December (block peach, folk variant)
specs.append(dict(name="w5-december",style="block",dur=18,music=["folk",3,0.95,173],clips={"a":cl("pen.mp4",6,10,"eq=brightness=0")},opt={"bgc":[255,214,170]},
 scenes=[[0,3.5,["SLOW DECEMBER?","FILL IT NOW"]],[3.5,7,["1. TEXT PAST","CLIENTS TODAY"]],[7,10.5,["2. OFFER A","PRE-HOLIDAY DEEP CLEAN"]],
         [10.5,14,["3. POST YOUR","REAL OPEN DATES"]],[14,18,["SAVE THIS","~FOLLOW FOR MORE"]]],
 cover=dict(lines=["SLOW DECEMBER?","FILL IT NOW"],frame=60)))
# FLAGSHIP Wed 11/25 6pm: 3 texts to fill December (bar, house variant, music only)
specs.append(dict(name="f-filldec",style="bar",dur=24,music=["house",5,1.09,174],
 clips={"a":cl("text2.mp4",0,10,"eq=brightness=-0.22"),"b":cl("planner.mp4",0,10,"eq=brightness=-0.22")},opt={"hl":YEL,"size":78},
 scenes=[[0,4,["CLEANING BUSINESS?","*3 TEXTS TO FILL","*DECEMBER"],"a"],
   [4,8,["TEXT 1 · PAST CLIENTS:","*\"WANT A CLEAN BEFORE","*THE HOLIDAYS?\""],"b"],
   [8,12,["TEXT 2 · RECURRING:","*\"WANT ME TO HOLD","*YOUR DECEMBER DATES?\""],"a"],
   [12,16,["TEXT 3 · OLD QUOTES:","*\"I HAVE 2 OPENINGS","*THE WEEK OF 12/14\""],"b"],
   [16,20,["USE YOUR REAL","*OPEN DATES ONLY"],"a"],[20,24,["SAVE THIS","*SEND THEM TODAY"],"b"]],
 cover=dict(lines=["3 TEXTS TO","*FILL DECEMBER","(copy them)"],frame=60,opt={"size":96})))
# Thu 11/26 6pm: Happy Thanksgiving (polaroid, dreamy variant)
specs.append(dict(name="w5-tday",style="polaroid",dur=15,music=["dreamy",1,0.9,175],clips={"a":cl("dinner.mp4",2,10,"eq=brightness=0")},opt={"label":"Happy Thanksgiving"},
 scenes=[[0,4,["Happy Thanksgiving","to every small business owner"]],[4,8,["Rest today.","The bookings can wait."]],[8,12,["Thank you for","being here"]],[12,15,["From Booked & Paid","Follow for more"]]],
 cover=dict(lines=["Happy Thanksgiving","to every small business owner"],frame=60)))
# Fri 11/27 6pm: you don't need a sale (shadow, rnb variant)
specs.append(dict(name="w5-nosale",style="shadow",dur=17,music=["rnb",-5,0.96,176],clips={"a":cl("vacuum.mp4",4,10)},opt={"size":86},
 scenes=[[0,3.5,["You don't need","a Black Friday sale"],{"tag":"IF YOU OWN A CLEANING BUSINESS"}],[3.5,7,["You need a reason","to book now"]],
         [7,10.5,["\"A deep clean before","your guests arrive\""]],[10.5,14,["Give real dates.","Keep your price."]],[14,17,["Save this","Follow for more"],{"tag":"SAVE THIS"}]],
 cover=dict(lines=["You don't need a","Black Friday sale"],frame=50,opt={"tag":"IF YOU OWN A CLEANING BUSINESS","size":90})))
# FLAGSHIP Sat 11/28 10am: Small Business Saturday (topcap, afro variant, music only)
specs.append(dict(name="f-smallbiz",style="topcap",dur=24,music=["afro",6,1.12,177],
 clips={"m":cl("mop.mp4",14,10,"eq=brightness=-0.12"),"s":cl("scroll.mp4",4,10,"eq=brightness=-0.12"),"w":cl("writing.mp4",6,10,"eq=brightness=-0.12")},opt={"size":70},
 scenes=[[0,4,["IF YOU OWN A CLEANING BUSINESS:","today is Small Business Saturday. Do these 4 free things"],"m"],
   [4,8,["1. Post a photo of you at work: \"I'm a local small business\""],"s"],[8,12,["2. Ask 3 happy clients to share your page"],"w"],
   [12,16,["3. Update your Google holiday hours + post an update"],"m"],[16,20,["4. Thank your clients publicly (with permission)"],"s"],
   [20,24,["Save this · Follow for more"],"w"]],
 cover=dict(clip="m",lines=["IF YOU OWN A CLEANING BUSINESS:","Small Business Saturday: 4 free things to do"],frame=60,opt={"size":80})))
# Sun 11/29 6pm: before December 1 checklist (subs, marimba variant)
specs.append(dict(name="w5-dec1",style="subs",dur=18,music=["marimba",-6,1.05,178],clips={"a":cl("coffee.mp4",0,9)},opt={"y":1120,"size":62},
 scenes=[[0,3.5,["Before December 1:","your 4-step checklist"]],[3.5,6.5,["1. Confirm December's schedule"]],[6.5,9.5,["2. Send clients your holiday hours"]],
         [9.5,12.5,["3. Ask this month's clients for reviews"]],[12.5,15.5,["4. New rates in January? Give 30 days' notice now"]],[15.5,18,["Save this · Follow for more"]]],
 cover=dict(lines=["Before December 1:","your 4-step checklist"],frame=60,opt={"size":84,"y":780})))
json.dump(specs,open("specs_w5.json","w"),indent=1); print(len(specs))
