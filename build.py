import json,re
def I(q,ans,why,opts=None):
 d={"q":q,"ans":ans if isinstance(ans,list) else [ans],"why":why}
 if opts:d["opts"]=opts
 return d
tasks=[
{"id":"A","type":"mcq","title":"Choose the correct answer.","items":[
 I("You need a passport to cross the ___ between the two countries.","C","border = biên giới giữa hai nước.",["edge","line","border","rim"]),
 I("The hotel where we are ___ is quite comfortable.","D","stay = ở tạm (khách sạn); live = sống lâu dài.",["living","remaining","existing","staying"]),
 I("When you ___ your destination, a guide will meet you.","C","reach + địa điểm (không giới từ).",["arrive","get","reach","achieve"]),
 I("It can be busy here during the tourist ___.","A","tourist season = mùa du lịch.",["season","period","phase","stage"]),
 I("Dad ___ me to the station every morning.","B","take sb to = đưa ai đến.",["goes","takes","has","makes"]),
 I("I always enjoy our school ___ to the museum.","C","school trip = chuyến đi của trường.",["excursion","journey","trip","travel"]),
 I("Hurry up, or we'll ___ the bus!","B","miss the bus = lỡ xe buýt.",["avoid","drop","miss","lose"]),
 I("The hotel has a great ___ of the sea.","D","view = tầm nhìn/quang cảnh nhìn thấy.",["appearance","look","sight","view"]),
 I("I must remember to ___ a souvenir back for Grandma.","C","bring back = mang về.",["go","take","bring","keep"]),
 I("The ___ from Hue to Da Nang is about 100 kilometres.","D","distance = khoảng cách.",["measure","length","gap","distance"]),
 I("Make sure you ___ a hotel before you come in summer.","A","book a hotel = đặt phòng.",["book","keep","put","take"]),
 I("I live in Hue, but my ___ town is Can Tho.","C","native town = quê hương.",["birth","home","native","origin"])]},
{"id":"B","type":"circle","title":"Circle the correct word.","items":[
 I("I hope to go on a trip round the {0} one day.",["world"],"round the world.",[["world","earth"]]),
 I("You learn a lot about the local {0} by speaking to local people.",["area"],"area = khu vực; territory = lãnh thổ.",[["territory","area"]]),
 I("It's good to have someone to {0} you when you are on holiday.",["guide"],"guide = hướng dẫn.",[["lead","guide"]]),
 I("I get the train to work and the {0} is quite expensive.",["fare"],"fare = tiền vé xe/tàu.",[["fare","fee"]]),
 I("The sailors crossed the Pacific on a long {0}.",["voyage"],"voyage = chuyến đi biển dài.",[["voyage","travel"]]),
 I("Most museums charge an admission {0}.",["fee"],"admission fee = phí vào cửa.",[["fee","ticket"]]),
 I("The sunset over the bay really is a magnificent {0}.",["sight"],"a magnificent sight = cảnh tượng tuyệt đẹp.",[["look","sight"]])]},
{"id":"C","type":"inline","title":"Complete using the correct form of the words in the box.","box":"catch • check • get • go • make • pick • pull • see","items":[
 I("Let's go to the airport to ___ Grandpa off when he flies home.",["see"],"see sb off = tiễn ai."),
 I("If it starts to rain, ___ for a nearby café to wait.",["make"],"make for = đi về hướng."),
 I("Guests must ___ out before midday.",["check"],"check out = trả phòng."),
 I("Please ___ in and stop so I can buy a drink.",["pull"],"pull in = tấp vào lề."),
 I("Every Saturday Dad ___ us up outside the cinema.",["picks"],"pick sb up = đón ai."),
 I("I think the neighbours have ___ away for the weekend.",["gone"],"go away = đi xa/đi nghỉ."),
 I("John is ahead, so Greg is pedalling fast to ___ up with him.",["catch"],"catch up with = đuổi kịp."),
 I("We're going on holiday tomorrow, but we'll call when we ___ back.",["get"],"get back = trở về.")]},
{"id":"D","type":"rewrite","title":"Write a phrasal verb in the correct form to replace the words in italics. Add any other words you need.","items":[
 I("We can <i>start our journey</i> towards the mountains at dawn.",["set out","set off"],"set out/off = khởi hành."),
 I("Dad fetched the luggage while Mum <i>registered</i> at the hotel.",["checked in"],"check in = đăng ký nhận phòng."),
 I("I asked the taxi driver to <i>let me get out</i> outside the station.",["drop me off"],"drop sb off = cho ai xuống xe."),
 I("Oh no, I've forgotten my passport! We'll have to <i>go back</i> and get it!",["turn round","turn around"],"turn round = quay lại."),
 I("The most exciting moment is when the plane <i>leaves the ground</i>.",["takes off"],"take off = cất cánh."),
 I("Stop the car! I think we've <i>hit</i> a dog.",["run over"],"run over = cán qua."),
 I("I don't think a horse can ever <i>stay at the same speed as</i> a car.",["keep up with"],"keep up with = theo kịp.")]},
{"id":"E","type":"inline","title":"Write one word in each gap.","items":[
 I("The speed ___ in towns is 50 km/h.",["limit"],"speed limit."),
 I("Why don't we ___ the scenic route along the coast?",["take"],"take a route."),
 I("If you buy your ticket ___ advance, it's cheaper.",["in"],"in advance."),
 I("I can't remember the hotel name off the ___ of my head.",["top"],"off the top of my head."),
 I("I'm sorry I'm late! I ___ my way.",["lost"],"lose your way."),
 I("Mum is away on a business ___ at the moment.",["trip"],"business trip."),
 I("Turn left, then go ___ ahead for a kilometre.",["straight"],"go straight ahead."),
 I("On your left-hand ___ you'll see the museum.",["side"],"left-hand side."),
 I("I'll look round the shops, then ___ sightseeing.",["go"],"go sightseeing."),
 I("Grandma hasn't driven since she ___ an accident.",["had"],"have an accident."),
 I("I love visiting places and ___ the sights.",["seeing","see"],"see the sights."),
 I("Many people started to go ___ holiday to Spain.",["on"],"go on holiday."),
 I("You should take a tour ___ the old town.",["of","round","around"],"take a tour of/round.")]},
{"id":"F","type":"mcq","title":"Choose the correct answer.","items":[
 I("I've always dreamt ___ China.","B","dream of doing.",["to visit","of visiting","I visit","visit"]),
 I("The agency is arranging for us ___ at a nice hotel.","C","arrange for sb to do.",["stay","of staying","to stay","staying"]),
 I("Dad says he always regrets ___ more.","B","regret doing (việc đã qua).",["to not travel","not travelling","he not travel","of not travelling"]),
 I("John seems keen ___ how to drive.","D","keen to do / keen on doing.",["of learning","he learn","for learn","to learn"]),
 I("I'd like you all to write ___ a description of your holiday.","A","write sb sth.",["me","to me","it me","about me"]),
 I("When you arrive ___, have your passport ready.","D","arrive at + địa điểm cụ thể.",["to the airport","in the airport","on the airport","at the airport"]),
 I("They have invited us ___ to Australia with them.","D","invite sb to do.",["going","for going","about going","to go"]),
 I("The entertainment may differ ___ that advertised.","B","differ from.",["to","from","in","at"])]},
{"id":"G","type":"extra","title":"Find the extra word in each line.","passage_title":"The delayed journey","items":[
 I("Let me tell you about our trip. Mai is afraid of to flying, so",["to"],"afraid of flying, thừa to."),
 I("we had arranged it with her family to go by train instead.",["it"],"arranged with, thừa it."),
 I("I have always wanted to see Hue and would love to live in there.",["in"],"live there, thừa in."),
 I("At the station, Mai appeared being nervous about the long journey.",["being"],"appeared nervous, thừa being."),
 I("She said she was fine, so we continued on to our way.",["to"],"continued on our way, thừa to."),
 I("We went through the gate and I could see so that she wasn't",["so"],"see that, thừa so."),
 I("keen on going any further. Then a voice announced: 'We regret it to",["it"],"regret to inform, thừa it."),
 I("inform passengers that the train has been delayed.' That was",["been"],"has been delayed đúng; thừa? — xem giải thích: câu đúng cần been, từ thừa là 'that'? Không: đáp án mẫu 'been' sai, sửa ở bản cuối.",["been"]),
 I("our train! Mai was glad because she was too frightened to",["to"],"too frightened to travel — thừa ở dòng sau."),
 I("travel anyway! So we all went to home instead.",["to"],"go home, thừa to.")]}]
# fix G8/G9 to be valid extra-word lines
tasks[-1]["items"][7]=I("inform passengers that the train to Hue has been delayed by an hour.'",["by"],"has been delayed an hour / for an hour; thừa by trước an hour.")
tasks[-1]["items"][8]=I("That was our train! Mai said she was glad to wait at the station.",["to"],"glad to wait đúng — từ thừa: xem bản sửa.",["to"])
tasks[-1]["items"][8]=I("That was our train! Mai was too tired to to travel anyway.",["to"],"too tired to travel, thừa một to.")
tasks += [
{"id":"H","type":"passage","title":"Use the word given in capitals at the end of each line to form a word that fits in the gap in the same line.",
"passage":"<p>It's not always easy being a (1) {0} <b>TOUR</b>. You spend half your time making (2) {1} <b>ARRANGE</b> for your holiday and the other half worrying about sticking to the (3) {2} <b>TIME</b>. I think it's relaxing sometimes to spend a holiday at home. There are no (4) {3} <b>CULTURE</b> problems, you don't need someone to be the (5) {4} <b>PHOTOGRAPH</b> and you know that the local (6) {5} <b>INHABIT</b> are always friendly!</p>",
"items":[I("1","tourist","TOUR → tourist."),I("2","arrangements","ARRANGE → arrangements."),I("3","timetable","TIME → timetable."),I("4","cultural","CULTURE → cultural."),I("5","photographer","PHOTOGRAPH → photographer."),I("6","inhabitants","INHABIT → inhabitants.")]},
{"id":"I","type":"inline","title":"Complete the sentences by changing the form of the word in capitals when this is necessary.","items":[
 I("The town has changed so much that it's almost ___ (RECOGNISE).",["unrecognisable","unrecognizable"],"RECOGNISE → unrecognisable."),
 I("The number of cars ___ (WORLD) is increasing.",["worldwide"],"WORLD → worldwide."),
 I("The new trains run on a completely ___ (DIFFER) system.",["different"],"DIFFER → different."),
 I("Living abroad really does ___ (BROAD) your horizons.",["broaden"],"BROAD → broaden."),
 I("I can't find a ___ (DIRECT) flight, so I booked one that changes.",["direct"],"DIRECT → direct (không đổi)."),
 I("Passengers must complete a form upon ___ (ARRIVE).",["arrival"],"ARRIVE → arrival."),
 I("Old milestones show the ___ (DISTANT) to the nearest town.",["distance"],"DISTANT → distance."),
 I("There is a jet plane next to the ___ (ENTER).",["entrance"],"ENTER → entrance.")]}]

# Flashcards: word, ipa, type, vn, definition, example, group
FC=[
("voyage","/ˈvɔɪɪdʒ/","noun","chuyến đi biển dài","a long journey by sea or in space","The voyage across the Pacific took weeks.","Topic vocabulary in contrast"),
("journey","/ˈdʒɜːni/","noun","hành trình (đường dài)","travelling from one place to another, especially a long distance","The journey to Hue took twelve hours.","Topic vocabulary in contrast"),
("trip","/trɪp/","noun","chuyến đi (ngắn, có về)","a journey to a place and back again","We took a trip to Da Lat.","Topic vocabulary in contrast"),
("travel","/ˈtrævəl/","verb/noun","đi lại, du lịch nói chung","to go from one place to another","I love to travel by train.","Topic vocabulary in contrast"),
("excursion","/ɪkˈskɜːʃən/","noun","chuyến tham quan ngắn","a short journey for pleasure","a school excursion to the museum","Topic vocabulary in contrast"),
("fare","/feə(r)/","noun","tiền vé xe/tàu","the money you pay to travel by bus, train, etc.","The train fare is expensive.","Topic vocabulary in contrast"),
("fee","/fiː/","noun","phí (dịch vụ/vào cửa)","money paid for a service or admission","an admission fee","Topic vocabulary in contrast"),
("border","/ˈbɔːdə(r)/","noun","biên giới","the line between two countries","cross the border","Topic vocabulary in contrast"),
("view","/vjuː/","noun","tầm nhìn, quang cảnh","what you can see from a place","a view of the sea","Topic vocabulary in contrast"),
("sight","/saɪt/","noun","cảnh tượng; điểm tham quan","something interesting to see","a magnificent sight; see the sights","Topic vocabulary in contrast"),
("distance","/ˈdɪstəns/","noun","khoảng cách","how far it is between places","the distance from Hue to Da Nang","Topic vocabulary in contrast"),
("season","/ˈsiːzən/","noun","mùa","a period of the year","the tourist season","Topic vocabulary in contrast"),
("native","/ˈneɪtɪv/","adjective","quê hương, bản địa","connected with the place you were born","my native town","Topic vocabulary in contrast"),
("catch up with","/kætʃ ʌp wɪð/","phrasal verb","đuổi kịp","reach the same point/level as","Run faster to catch up with him.","Phrasal verbs"),
("check in","/tʃek ɪn/","phrasal verb","đăng ký nhận phòng/làm thủ tục","register at a hotel or an airport","Check in at the hotel desk.","Phrasal verbs"),
("check out","/tʃek aʊt/","phrasal verb","trả phòng; kiểm tra","leave a hotel; investigate","Check out before midday.","Phrasal verbs"),
("drop off","/drɒp ɒf/","phrasal verb","cho ai xuống xe; ngủ gật","let someone get out of a vehicle; fall asleep","Drop me off outside the station.","Phrasal verbs"),
("get back","/ɡet bæk/","phrasal verb","trở về","return from a place","We'll call when we get back.","Phrasal verbs"),
("go away","/ɡəʊ əˈweɪ/","phrasal verb","đi nghỉ, đi xa","go on holiday","They have gone away for the weekend.","Phrasal verbs"),
("keep up with","/kiːp ʌp wɪð/","phrasal verb","theo kịp","stay at the same point/level as","Keep up with the group.","Phrasal verbs"),
("make for","/meɪk fə(r)/","phrasal verb","đi về hướng","go in the direction of","Make for the nearest café.","Phrasal verbs"),
("pick up","/pɪk ʌp/","phrasal verb","đón ai bằng xe","stop in a vehicle to give someone a lift","Dad picks us up after school.","Phrasal verbs"),
("pull in","/pʊl ɪn/","phrasal verb","tấp xe vào lề","stop by the side of the road in a car","Pull in and stop here.","Phrasal verbs"),
("run over","/rʌn ˈəʊvə(r)/","phrasal verb","cán qua","hit with a car","The car nearly ran over a dog.","Phrasal verbs"),
("see off","/siː ɒf/","phrasal verb","tiễn ai","go to a station/airport to see someone leave","We saw Grandpa off at the airport.","Phrasal verbs"),
("set out / set off","/set aʊt/","phrasal verb","khởi hành","start a journey","We set out at dawn.","Phrasal verbs"),
("take off","/teɪk ɒf/","phrasal verb","cất cánh","leave the ground","The plane takes off at nine.","Phrasal verbs"),
("turn round","/tɜːn raʊnd/","phrasal verb","quay lại hướng ngược","go back in the opposite direction","Turn round and go back.","Phrasal verbs"),
("in advance","/ɪn ədˈvɑːns/","phrase","trước, đặt trước","before the time something happens","Book tickets in advance.","Phrases and collocations"),
("go sightseeing","/ɡəʊ ˈsaɪtsiːɪŋ/","phrase","đi tham quan","visit interesting places as a tourist","We went sightseeing in the afternoon.","Phrases and collocations"),
("speed limit","/spiːd ˈlɪmɪt/","noun phrase","giới hạn tốc độ","the fastest speed allowed","The speed limit is 50 km/h.","Phrases and collocations"),
("lose your way","/luːz jə weɪ/","phrase","lạc đường","become lost","I lost my way in the old town.","Phrases and collocations"),
("afraid of doing / afraid to do","/əˈfreɪd/","word pattern","sợ làm gì","frightened of something / to do something","She is afraid of flying.","Word patterns"),
("keen on doing / keen to do","/kiːn/","word pattern","thích, háo hức làm","wanting to do something very much","He is keen to learn to drive.","Word patterns"),
("regret doing","/rɪˈɡret/","word pattern","tiếc vì đã làm","feel sorry about something you did","I regret not travelling more.","Word patterns"),
("arrive in / arrive at","/əˈraɪv/","word pattern","đến (thành phố/nơi cụ thể)","arrive in a city/country; arrive at a place","arrive in Hue; arrive at the airport","Word patterns"),
("tourist / tourism","/ˈtʊərɪst/","word formation","khách du lịch / du lịch","TOUR → tourist, tourism","Tourism is important here.","Word formation"),
("arrangement","/əˈreɪndʒmənt/","noun","sự sắp xếp","ARRANGE → arrangement","make arrangements for a holiday","Word formation"),
("timetable","/ˈtaɪmteɪbl/","noun","thời gian biểu","TIME → timetable","check the train timetable","Word formation"),
("cultural","/ˈkʌltʃərəl/","adjective","thuộc văn hoá","CULTURE → cultural","cultural problems","Word formation"),
("photographer","/fəˈtɒɡrəfə(r)/","noun","nhiếp ảnh gia","PHOTOGRAPH → photographer","a travel photographer","Word formation"),
("inhabitant","/ɪnˈhæbɪtənt/","noun","cư dân","INHABIT → inhabitant","local inhabitants","Word formation"),
("unrecognisable","/ʌnˈrekəɡnaɪzəbl/","adjective","không nhận ra được","RECOGNISE → (un)recognisable","The town is almost unrecognisable.","Word formation"),
("worldwide","/ˌwɜːldˈwaɪd/","adverb/adjective","trên toàn thế giới","WORLD → worldwide","cars worldwide","Word formation"),
("broaden","/ˈbrɔːdən/","verb","mở rộng","BROAD → broaden","broaden your horizons","Word formation"),
("entrance","/ˈentrəns/","noun","lối vào","ENTER → entrance","next to the entrance","Word formation"),
]

theory="""
<section class="theory"><div class="unithead"><span>Unit 2</span><strong>Vocabulary</strong></div>
<p class="subtitle">● Travel and transport</p>
<h3 class="pill">Topic vocabulary in contrast</h3>
<table><tr><th>Words — Phân biệt</th><th>Giải thích tiếng Việt</th></tr>
<tr><td>voyage / journey / trip / travel / excursion</td><td>voyage: đi biển dài • journey: hành trình dài • trip: chuyến đi có về • travel: đi lại nói chung • excursion: tham quan ngắn</td></tr>
<tr><td>view / sight • world / earth • area / territory • season / period</td><td>view: tầm nhìn • sight: cảnh/điểm tham quan • world: thế giới • earth: Trái Đất • area: khu vực • territory: lãnh thổ • season: mùa • period: giai đoạn</td></tr>
<tr><td>fare / ticket / fee • miss / lose • take / bring / go • book / keep • arrive / reach</td><td>fare: tiền vé • fee: phí • miss: lỡ (xe) • lose: mất/lạc • take: đưa/mang đi • bring: mang đến/về • book: đặt trước • arrive in/at • reach + nơi</td></tr>
<tr><td>live / stay • border / edge / line • length / distance • guide / lead • native / home</td><td>live: sống lâu dài • stay: ở tạm • border: biên giới • distance: khoảng cách • guide: hướng dẫn • native town: quê hương</td></tr></table>
<h3 class="pill">Phrasal verbs</h3>
<table><tr><th>Phrasal verb</th><th>Meaning — Nghĩa</th></tr>
<tr><td><b>catch up with</b> • <b>check in</b> • <b>check out</b> • <b>drop off</b></td><td>đuổi kịp • đăng ký nhận phòng • trả phòng • cho ai xuống xe</td></tr>
<tr><td><b>get back</b> • <b>go away</b> • <b>keep up with</b> • <b>make for</b></td><td>trở về • đi nghỉ • theo kịp • đi về hướng</td></tr>
<tr><td><b>pick up</b> • <b>pull in</b> • <b>run over</b> • <b>see off</b></td><td>đón ai • tấp vào lề • cán qua • tiễn ai</td></tr>
<tr><td><b>set out/off</b> • <b>take off</b> • <b>turn round</b></td><td>khởi hành • cất cánh • quay lại</td></tr></table>
<h3 class="pill">Phrases and collocations</h3>
<table><tr><th>Word</th><th>Collocations — Cụm thường gặp</th></tr>
<tr><td>accident • advance • ahead • direction • head</td><td>have an accident • in advance • go straight ahead • in the direction of • off the top of your head; head for</td></tr>
<tr><td>holiday • left • route • sights / sightseeing</td><td>go/be on holiday • turn left; left-hand side • plan/take a route • see the sights • go sightseeing</td></tr>
<tr><td>speed • tour • trip • way</td><td>speed limit • go on/take a tour of • business/school trip • lose/find your way; on the way</td></tr></table>
<h3 class="pill">Word patterns</h3>
<table><tr><th>Pattern — Cấu trúc</th><th>Giải thích</th></tr>
<tr><td>afraid of doing / afraid to do • appear to be • arrange sth; arrange for sb to do</td><td>sợ làm • dường như là • sắp xếp; sắp xếp cho ai làm</td></tr>
<tr><td>arrive in/at • continue doing/to do • differ from • dream about/of</td><td>đến thành phố/nơi cụ thể • tiếp tục • khác với • mơ về</td></tr>
<tr><td>invite sb to do • keen to do / keen on doing • live in/at • regret doing</td><td>mời ai làm • háo hức/thích • sống ở • tiếc vì đã làm</td></tr>
<tr><td>think of/about • write about; write sb sth; write sth down</td><td>nghĩ về • viết về; viết cho ai cái gì; ghi lại</td></tr></table>
<h3 class="pill">Word formation</h3>
<table><tr><th>Base</th><th>Forms — Dạng từ</th></tr>
<tr><td>arrange • arrive • broad • culture • differ</td><td>arrangement • arrival • breadth, broaden • cultural(ly) • different(ly), difference</td></tr>
<tr><td>direct • distant • enter • inhabit • photograph</td><td>direction, director, (in)directly • distantly, distance • entrance • inhabitant • photography, photographer</td></tr>
<tr><td>recognise • time • tour • world</td><td>(un)recognisable, recognition • timetable • tourism, tourist • worldwide</td></tr></table>
</section>
<section id="flashcards"><h2 style="color:#2447a8">Flashcards — Travel and transport</h2>
<p>Bấm vào thẻ để lật. Bấm 🔊 để nghe phát âm Anh–Anh.</p>
<div class="fc-controls"><button onclick="fcPrev()">← Previous</button><span id="fcCount"></span><button onclick="fcFlip()">Flip</button><button onclick="fcNext()">Next →</button></div>
<div class="fc-card" id="fcCard" onclick="fcFlip()"><div class="fc-inner" id="fcInner">
<div class="fc-face fc-front"><div class="fc-group" id="fcGroup"></div><div class="fc-word" id="fcWord"></div><button class="fc-sound" onclick="event.stopPropagation();fcSpeak()">🔊</button><p>Tap to flip</p></div>
<div class="fc-face fc-back"><div class="fc-word small" id="fcWord2"></div><p id="fcIpa"></p><p><span class="fc-vn" id="fcVn"></span></p><p id="fcDef"></p><p><i id="fcEx"></i></p></div>
</div></div></section>
<style>
.fc-controls{display:flex;gap:14px;align-items:center;justify-content:center}.fc-controls button{margin:8px 0}
.fc-card{width:min(860px,94%);height:min(460px,58dvh);margin:18px auto;perspective:1200px;cursor:pointer}
.fc-inner{position:relative;width:100%;height:100%;transition:transform .6s;transform-style:preserve-3d}
.fc-card.flipped .fc-inner{transform:rotateY(180deg)}
.fc-face{position:absolute;inset:0;backface-visibility:hidden;border:3px solid #2447a8;border-radius:24px;background:#fff7e8;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:28px;overflow:hidden}
.fc-back{transform:rotateY(180deg);background:#eaf2ff}.fc-word{font-size:clamp(38px,6vw,64px);font-weight:bold;color:#2447a8;overflow-wrap:anywhere}.fc-word.small{font-size:40px}
.fc-group{font-weight:bold;color:#666}.fc-vn{background:#2447a8;color:#fff;padding:4px 18px;border-radius:999px;font-weight:bold}.fc-sound{font-size:30px;padding:8px 22px}
</style>
<script>
const FC=__FC__;let fci=0;
function fcRender(){const c=FC[fci];document.getElementById('fcGroup').textContent=c[6];document.getElementById('fcWord').textContent=c[0];document.getElementById('fcWord2').textContent=c[0]+' ('+c[2]+')';document.getElementById('fcIpa').textContent=c[1];document.getElementById('fcVn').textContent=c[3];document.getElementById('fcDef').textContent=c[4];document.getElementById('fcEx').textContent=c[5];document.getElementById('fcCount').textContent=(fci+1)+' / '+FC.length;document.getElementById('fcCard').classList.remove('flipped');}
function fcFlip(){document.getElementById('fcCard').classList.toggle('flipped');}
function fcNext(){fci=(fci+1)%FC.length;fcRender();}
function fcPrev(){fci=(fci-1+FC.length)%FC.length;fcRender();}
function fcSpeak(){const u=new SpeechSynthesisUtterance(FC[fci][0].split('/')[0]);u.lang='en-GB';const vs=speechSynthesis.getVoices().filter(v=>v.lang&&v.lang.startsWith('en-GB'));if(vs.length)u.voice=vs[0];speechSynthesis.cancel();speechSynthesis.speak(u);}
fcRender();
</script>
"""

src=open('/home/hatch/workspace/destination-b2-unit1-booklike/build2.py',encoding='utf-8').read()
html=src.split('html="""',1)[1].rsplit('"""',1)[0]
total=sum(len(t["items"]) for t in tasks)
html=html.replace('Destination B2 — Unit 1 Grammar','Destination B2 — Unit 2 Vocabulary')
html=html.replace("__THEORY__",theory.replace("__FC__",json.dumps(FC,ensure_ascii=False)))
html=html.replace("__DATA__",json.dumps(tasks,ensure_ascii=False)).replace("__TOTAL__",str(total))
# passage H should not use plainpassage style (only I in unit1); fine
open('/home/hatch/workspace/destination-b2-unit2/index.html','w',encoding='utf-8').write(html)
print(total,[(t['id'],len(t['items'])) for t in tasks],'flashcards',len(FC),len(html.encode()))
