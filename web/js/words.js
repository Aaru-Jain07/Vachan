// key|English|हिन्दी|मराठी
const R = `
st_open|Opening your building…|आपकी बिल्डिंग खुल रही है…|तुमची इमारत उघडत आहोत…
st_load|Opening the agreements…|करारनामे खुल रहे हैं…|करारनामे उघडत आहोत…
tr_h|Guided tour|गाइडेड टूर|मार्गदर्शक फेरी
tr_p|Pick a side. Each tour has three steps you do yourself, and each step ticks when the building's record shows it.|एक पक्ष चुनिए। हर टूर में तीन काम हैं जो आप खुद करते हैं। रिकॉर्ड में दिखते ही काम पर टिक लग जाता है।|एक बाजू निवडा. प्रत्येक फेरीत तीन कामे आहेत जी तुम्ही स्वतः करता. नोंदीत दिसताच कामावर खूण होते.
tr_close|Close the tour|टूर बंद करें|फेरी बंद करा
tr_c|Committee: read the agreement|कमेटी: करारनामा पढ़वाएँ|कमिटी: करार वाचून घ्या
tr_cp|Find every promise, check it, hold the move-out|हर वादा ढूँढें, जाँचें, घर छोड़ना रोकें|प्रत्येक वचन शोधा, तपासा, घर सोडणे थांबवा
tr_f|Family: track your rent|परिवार: अपना किराया देखें|कुटुंब: आपले भाडे पाहा
tr_fp|Mark what came, ask a question, note what you pay|जो मिला वह लिखें, सवाल पूछें, अपना खर्च लिखें|जे मिळाले ते नोंदवा, प्रश्न विचारा, आपला खर्च लिहा
tr_b|Builder: show what you paid|बिल्डर: जो दिया वह दिखाएँ|बिल्डर: जे दिले ते दाखवा
tr_bp|Say a payment went, the family confirms, mark the work|भुगतान बताएँ, परिवार पुष्टि करे, काम दर्ज करें|पैसे दिल्याचे सांगा, कुटुंब खात्री करते, काम नोंदवा
tr_of|{a} of {b} done|{b} में से {a} पूरे|{b} पैकी {a} पूर्ण
tr_done|All done|सब पूरा|सर्व पूर्ण
tr_fill|Paste lines from this agreement's PDF|इस करारनामे की PDF की लाइनें चिपकाएँ|या कराराच्या PDF मधील ओळी चिकटवा
tr_c1|Read the agreement|करारनामा पढ़वाएँ|करार वाचून घ्या
tr_c1h|In Sign, add the PDF or paste its text, then press Read it. Vachan lists each promise with its clause.|करार टैब में PDF डालें या टेक्स्ट चिपकाएँ, फिर पढ़ें दबाएँ। Vachan हर वादा उसकी धारा के साथ दिखाता है।|करार टॅबमध्ये PDF टाका किंवा मजकूर चिकटवा, मग वाचा दाबा. Vachan प्रत्येक वचन त्याच्या कलमासह दाखवते.
tr_c2|Check a promise|एक वादा जाँचें|एक वचन तपासा
tr_c2h|Compare a figure with the quoted words and press This is right. Only checked promises are counted.|रकम को उद्धृत शब्दों से मिलाएँ और यह सही है दबाएँ। सिर्फ़ जाँचे गए वादे गिने जाते हैं।|रक्कम उद्धृत शब्दांशी जुळवा आणि हे बरोबर आहे दाबा. फक्त तपासलेली वचने मोजली जातात.
tr_c3|Tick a check before anyone moves out|घर छोड़ने से पहले एक जाँच पर टिक करें|घर सोडण्यापूर्वी एका तपासणीवर खूण करा
tr_c3h|In Move out, tick one of the six things that must be in hand, like the bank guarantee.|घर छोड़ना टैब में छह में से एक चीज़ पर टिक करें, जैसे बैंक गारंटी।|घर सोडणे टॅबमध्ये सहापैकी एकावर खूण करा, उदा. बँक हमी.
tr_end_c|The committee's side is done. Families now see only promises you checked.|कमेटी का हिस्सा पूरा। परिवार अब सिर्फ़ आपके जाँचे वादे देखते हैं।|कमिटीचा भाग पूर्ण. कुटुंबे आता फक्त तुम्ही तपासलेली वचने पाहतात.
tr_f1|Mark one month's rent|एक महीने का किराया दर्ज करें|एका महिन्याचे भाडे नोंदवा
tr_f1h|In Rent, press It came or Did not come on any month. Your window on the building changes with it.|किराया टैब में किसी भी महीने पर मिल गया या नहीं आया दबाएँ। बिल्डिंग पर आपकी खिड़की बदल जाती है।|भाडे टॅबमध्ये कोणत्याही महिन्यावर मिळाले किंवा आले नाही दाबा. इमारतीवरची तुमची खिडकी बदलते.
tr_f2|Ask Vachan a question|Vachan से सवाल पूछें|Vachan ला प्रश्न विचारा
tr_f2h|Type or speak, in English, Hindi or Marathi. The answer names the clause it comes from.|लिखें या बोलें, हिंदी, मराठी या अंग्रेज़ी में। जवाब में वह धारा होती है जिससे वह आया।|लिहा किंवा बोला, मराठी, हिंदी किंवा इंग्रजीत. उत्तरात ते ज्या कलमातून आले ते असते.
tr_f3|Write the rent you really pay|जो किराया आप सच में देते हैं वह लिखें|तुम्ही खरोखर देता ते भाडे लिहा
tr_f3h|At the bottom of Rent. Vachan shows how much comes from your own pocket. Only you and the committee see it.|किराया टैब के नीचे। Vachan दिखाता है कि आपकी जेब से कितना जा रहा है। यह सिर्फ़ आप और कमेटी देखते हैं।|भाडे टॅबच्या तळाशी. तुमच्या खिशातून किती जाते ते Vachan दाखवते. हे फक्त तुम्ही आणि कमिटी पाहता.
tr_end_f|The family's side is done. The committee sees your marks in its building view.|परिवार का हिस्सा पूरा। कमेटी अपनी बिल्डिंग में आपके निशान देखती है।|कुटुंबाचा भाग पूर्ण. कमिटी तिच्या इमारतीत तुमच्या नोंदी पाहते.
tr_b1|Say a rent payment went out|बताएँ कि किराया भेजा गया|भाडे पाठवल्याचे सांगा
tr_b1h|As the builder, press I paid this on a month and give the bank reference.|बिल्डर बनकर किसी महीने पर मैंने दे दिया दबाएँ और बैंक रेफ़रेंस दें।|बिल्डर म्हणून एका महिन्यावर मी दिले दाबा आणि बँक संदर्भ द्या.
tr_b2|Confirm it as the family|परिवार बनकर पुष्टि करें|कुटुंब म्हणून खात्री करा
tr_b2h|Now you are the family. Press It came on the same month. Only families and the committee can say money arrived.|अब आप परिवार हैं। उसी महीने पर मिल गया दबाएँ। पैसा आया, यह सिर्फ़ परिवार या कमेटी कह सकते हैं।|आता तुम्ही कुटुंब आहात. त्याच महिन्यावर मिळाले दाबा. पैसे आले हे फक्त कुटुंब किंवा कमिटी सांगू शकते.
tr_b3|Mark a work stage done|काम का एक चरण दर्ज करें|कामाचा एक टप्पा नोंदवा
tr_b3h|In Build, set the date for a stage. The committee's date sits next to yours.|निर्माण टैब में किसी चरण की तारीख डालें। कमेटी की तारीख आपकी तारीख के साथ दिखती है।|बांधकाम टॅबमध्ये एका टप्प्याची तारीख टाका. कमिटीची तारीख तुमच्या शेजारी दिसते.
tr_end_b|The builder's side is done. Every payment shows who said it and who confirmed it.|बिल्डर का हिस्सा पूरा। हर भुगतान पर लिखा है किसने कहा और किसने पुष्टि की।|बिल्डरचा भाग पूर्ण. प्रत्येक पैशावर कोणी सांगितले आणि कोणी खात्री केली ते दिसते.
tr_land|Take a guided tour|गाइडेड टूर लें|मार्गदर्शक फेरी घ्या
home|Home|होम|मुख्य
jour|Journey|सफ़र|प्रवास
feat|What it does|क्या करता है|काय करते
cases|Real cases|असली मामले|खरी प्रकरणे
faq|Questions|सवाल|प्रश्न
open|Open my building|मेरी बिल्डिंग खोलें|माझी इमारत उघडा
try|Try it with a real agreement|असली करारनामे के साथ आज़माएँ|खऱ्या करारासह करून पाहा
back|Back|पीछे|मागे
next|Next|आगे|पुढे
save|Save|सहेजें|जतन करा
cancel|Cancel|रद्द करें|रद्द करा
edit|Change|बदलें|बदला
add|Add|जोड़ें|जोडा
fam|Family|परिवार|कुटुंब
com|Committee|कमेटी|कमिटी
bld|Builder|बिल्डर|बिल्डर
s_choose|Choose|चुनना|निवड
s_sign|Sign|करार|करार
s_move|Move out|घर छोड़ना|घर सोडणे
s_rent|Rent|किराया|भाडे
s_build|Build|निर्माण|बांधकाम
s_keys|Keys|चाबी|चावी
s_file|File|फ़ाइल|फाइल
w_ok|All received|सब मिला|सर्व मिळाले
w_ask|Not marked yet|अभी दर्ज नहीं|अजून नोंद नाही
w_said|Builder says paid|बिल्डर कहता है दे दिया|बिल्डर म्हणतो दिले
w_red|Did not come|नहीं आया|आले नाही
w_wait|Nothing due yet|अभी कुछ देय नहीं|अजून काही देय नाही
rent|Monthly rent|महीने का किराया|दरमहा भाडे
shifting|Shifting money|सामान ले जाने का पैसा|सामान हलवण्याचे पैसे
brokerage|Brokerage|दलाली|दलाली
deposit|Deposit for the rented home|किराये के घर का डिपॉज़िट|भाड्याच्या घराची अनामत
hardship|Hardship money|तकलीफ़ का मुआवज़ा|त्रासाची भरपाई
corpus|Corpus|कॉर्पस फंड|कॉर्पस फंड
guarantee|Bank guarantee|बैंक गारंटी|बँक हमी
months|Time to finish|काम पूरा होने का समय|काम पूर्ण होण्याची मुदत
grace|Extra time allowed|अतिरिक्त समय|वाढीव मुदत
penalty|Penalty for delay|देरी का जुर्माना|विलंबाचा दंड
interest|Interest on late payment|देर से पैसे पर ब्याज|उशिरा पैशांवरील व्याज
area|New flat size|नए घर का साइज़|नव्या घराचे क्षेत्रफळ
short|Payment for missing area|कम जगह का पैसा|कमी जागेचे पैसे
defect|Free repair after keys|चाबी के बाद मुफ़्त मरम्मत|चावीनंतर मोफत दुरुस्ती
parking|Parking|पार्किंग|पार्किंग
up|Yearly rent increase|किराये में बढ़ोतरी|भाड्यात वाढ
u_mon|a month|महीना|दरमहा
u_sqft|per sq ft|प्रति वर्ग फुट|प्रति चौ. फूट
u_soc|to the society|सोसाइटी को|सोसायटीला
u_rent|months of rent|महीने का किराया|महिन्यांचे भाडे
u_m|months|महीने|महिने
u_y|years|साल|वर्षे
u_y1|year|साल|वर्ष
u_more|more than now|अभी से ज़्यादा|आत्तापेक्षा जास्त
u_sf|sq ft|वर्ग फुट|चौ. फूट
u_yr|a year|साल का|वर्षाला
upv|then +{p}% every {n} months|फिर हर {n} महीने +{p}%|नंतर दर {n} महिन्यांनी +{p}%
clause|Clause {c}|धारा {c}|कलम {c}
r_h|Your money|आपका पैसा|तुमचे पैसे
r_left|not marked as received|मिला दर्ज नहीं|मिळाल्याची नोंद नाही
r_none|Everything due so far is marked as received.|अब तक जो देय था, सब मिला दर्ज है।|आतापर्यंत देय असलेले सर्व मिळाल्याची नोंद आहे.
r_got|It came|मिल गया|मिळाले
r_no|Did not come|नहीं आया|आले नाही
r_part|Only part came|कुछ ही आया|थोडेच आले
r_undo|Undo|वापस लें|मागे घ्या
r_many|All {n} came up to today: {a}|आज तक के सभी {n} आ गए: {a}|आजपर्यंतचे सर्व {n} आले: {a}
r_next|Next: {a} on {d}|अगला: {a}, {d}|पुढील: {a}, {d}
r_days|{n} days late|{n} दिन की देरी|{n} दिवस उशीर
r_int|Interest so far|अब तक का ब्याज|आतापर्यंतचे व्याज
r_due|Due {d}|देय {d}|देय {d}
r_nod|Add the date you left your home, and the dues will appear here.|घर छोड़ने की तारीख़ डालिए, फिर बाकी पैसा यहाँ दिखेगा।|घर सोडल्याची तारीख भरा, मग येणे रक्कम इथे दिसेल.
r_real|What rent do you really pay now?|अभी आप असल में कितना किराया देते हैं?|तुम्ही सध्या प्रत्यक्षात किती भाडे देता?
r_realp|Only you and the committee see this.|यह सिर्फ़ आप और कमेटी देखते हैं।|हे फक्त तुम्हाला आणि कमिटीला दिसते.
r_gap|You add {a} from your own pocket every month.|आप हर महीने {a} अपनी जेब से देते हैं।|तुम्ही दरमहा {a} स्वतःच्या खिशातून देता.
r_paid|I paid this|मैंने दे दिया|मी दिले
r_ref|Bank reference number|बैंक का रेफ़रेंस नंबर|बँक संदर्भ क्रमांक
r_ref2|Ref {r}|रेफ़ {r}|संदर्भ {r}
r_all|All flats|सभी घर|सर्व घरे
r_pick|Tap a window to open that flat.|घर खोलने के लिए खिड़की दबाइए।|घर उघडण्यासाठी खिडकीवर टॅप करा.
r_flat|Flat {n}|घर {n}|घर {n}
r_tleft|Not marked, whole building|पूरी बिल्डिंग, दर्ज नहीं|संपूर्ण इमारत, नोंद नाही
r_tno|Families say it did not come|परिवार कहते हैं नहीं आया|कुटुंबे म्हणतात आले नाही
r_tcame|Received|मिला|मिळाले
rec|Builder's record|बिल्डर का रिकॉर्ड|बिल्डरची नोंद
rec_l|{on} on time, {late} late, {no} did not come, {open} not marked|{on} समय पर, {late} देर से, {no} नहीं आए, {open} दर्ज नहीं|{on} वेळेवर, {late} उशिरा, {no} आले नाहीत, {open} नोंद नाही
g_h|Read the agreement|करारनामा पढ़वाएँ|करार वाचून घ्या
g_p|Add the PDF or paste the text. Vachan finds what the builder promised and shows the exact words. Nothing counts until you say it is right.|PDF डालिए या टेक्स्ट चिपकाइए। वचन बिल्डर के वादे ढूँढकर वही शब्द दिखाता है। जब तक आप सही न कहें, कुछ नहीं गिना जाता।|PDF टाका किंवा मजकूर चिकटवा. वचन बिल्डरची वचने शोधून तेच शब्द दाखवते. तुम्ही बरोबर म्हणेपर्यंत काहीही मोजले जात नाही.
g_pdf|Choose the PDF|PDF चुनें|PDF निवडा
g_paste|Paste the text here|टेक्स्ट यहाँ चिपकाएँ|मजकूर इथे चिकटवा
g_read|Read it|पढ़ें|वाचा
g_busy|Reading page {a} of {b}|पेज {a} / {b} पढ़ रहे हैं|पान {a} / {b} वाचत आहे
g_find|Finding the promises|वादे ढूँढ रहे हैं|वचने शोधत आहे
g_found|{n} promises found. Check each one.|{n} वादे मिले। हर एक जाँचिए।|{n} वचने सापडली. प्रत्येक तपासा.
g_nof|No promise with a figure was found. Is this the development agreement?|रकम वाला कोई वादा नहीं मिला। क्या यह डेवलपमेंट एग्रीमेंट है?|रक्कम असलेले वचन सापडले नाही. हा डेव्हलपमेंट करार आहे का?
g_ok|This is right|यह सही है|हे बरोबर आहे
g_okall|All of these are right|ये सब सही हैं|हे सर्व बरोबर आहे
g_wait|Waiting for the committee to check|कमेटी की जाँच बाकी|कमिटीची तपासणी बाकी
g_note|The figure says {f} but the words say "{w}". Get this corrected in writing.|अंकों में {f} है पर शब्दों में "{w}"। इसे लिखित में ठीक करवाइए।|अंकात {f} आहे पण अक्षरात "{w}" आहे. हे लेखी दुरुस्त करून घ्या.
g_other|Another reading says {v}. Pick the right one.|दूसरी बार पढ़ने पर {v} आया। सही वाला चुनिए।|दुसऱ्या वाचनात {v} आले. बरोबर ते निवडा.
g_use|Use this|यह लें|हे घ्या
g_hand|Add a promise by hand|वादा खुद लिखें|वचन स्वतः लिहा
g_drop|Remove|हटाएँ|काढा
m_h|What is missing|क्या छूटा है|काय राहिले आहे
m_ok|Nothing important is missing.|कोई ज़रूरी बात नहीं छूटी।|महत्त्वाचे काही राहिलेले नाही.
m_miss|Not in the agreement|करारनामे में नहीं|करारात नाही
m_weak|Look at this again|इसे फिर देखिए|हे पुन्हा पाहा
m_have|Covered|मौजूद|आहे
m_ex|{p} has it: {v}|{p} में है: {v}|{p} मध्ये आहे: {v}
m_copy|Copy the sentence to ask|पूछने वाला वाक्य कॉपी करें|विचारण्याचे वाक्य कॉपी करा
m_copied|Copied|कॉपी हो गया|कॉपी झाले
m_rule|State directions 2019, point {r}|सरकारी निर्देश 2019, बिंदु {r}|शासन निर्देश 2019, मुद्दा {r}
y_rent|Without a figure, every month becomes a new argument.|रकम न हो तो हर महीने नया झगड़ा।|रक्कम नसेल तर दर महिन्याला नवा वाद.
y_guarantee|This is the only money the society can reach by itself if the builder stops.|बिल्डर रुक जाए तो सोसाइटी अपने आप सिर्फ़ यही पैसा ले सकती है।|बिल्डर थांबला तर सोसायटी स्वतः फक्त हेच पैसे घेऊ शकते.
y_guaranteethin|It covers only {n} months of rent for everyone.|यह सबका सिर्फ़ {n} महीने का किराया चलाएगी।|ही सर्वांचे फक्त {n} महिन्यांचे भाडे भागवेल.
y_months|Without a last date, no one can say the work is late.|आख़िरी तारीख़ न हो तो देरी साबित नहीं होती।|शेवटची तारीख नसेल तर उशीर सिद्ध होत नाही.
y_monthslong|The 2019 directions say 2 years, or 3 in special cases.|2019 के निर्देश 2 साल कहते हैं, ख़ास मामलों में 3।|2019 चे निर्देश 2 वर्षे म्हणतात, विशेष बाबतीत 3.
y_penalty|A delay that costs nothing can go on for years.|जिस देरी का कोई दाम नहीं, वह सालों चलती है।|ज्या विलंबाची किंमत नाही, तो वर्षानुवर्षे चालतो.
y_area|You must be able to measure the new flat against a number.|नया घर नापकर मिलाने के लिए लिखा हुआ नंबर चाहिए।|नवे घर मोजून ताडण्यासाठी लिहिलेला आकडा हवा.
y_up|Rents around you will rise even if yours does not.|आपका किराया न बढ़े, पर आसपास का बढ़ेगा।|तुमचे भाडे वाढले नाही तरी आजूबाजूचे वाढेल.
y_interest|Late rent then costs the builder something.|तब देर से किराया देना बिल्डर को महँगा पड़ेगा।|मग उशिरा भाडे देणे बिल्डरला महाग पडेल.
y_corpus|It helps pay the higher maintenance of a taller building.|ऊँची बिल्डिंग का ज़्यादा मेंटेनेंस इससे निकलता है।|उंच इमारतीचा जास्त देखभाल खर्च यातून निघतो.
y_shifting|You will move twice.|आपको दो बार सामान ले जाना होगा।|तुम्हाला दोनदा सामान हलवावे लागेल.
y_brokerage|You may need a new rented home every 11 months.|हर 11 महीने में नया किराये का घर लग सकता है।|दर 11 महिन्यांनी नवे भाड्याचे घर लागू शकते.
y_grace|Extra time should have an end too.|अतिरिक्त समय की भी हद होनी चाहिए।|वाढीव मुदतीलाही मर्यादा हवी.
y_short|If the flat comes out smaller, this says what you get.|घर छोटा निकले तो क्या मिलेगा, यह बताता है।|घर लहान निघाले तर काय मिळेल हे सांगते.
y_defect|Leaks usually show after the first monsoon.|लीकेज अक्सर पहली बारिश के बाद दिखता है।|गळती सहसा पहिल्या पावसानंतर दिसते.
y_parking|Say how many, and whether it is open, stilt or stack.|कितनी, और खुली, स्टिल्ट या स्टैक, यह लिखवाइए।|किती, आणि उघडी, स्टिल्ट की स्टॅक, हे लिहून घ्या.
y_words|The figure and the words do not match.|अंक और शब्द मेल नहीं खाते।|अंक आणि अक्षरे जुळत नाहीत.
law|The Bombay High Court has said the 20% bank guarantee is recommended, not compulsory. So it must be written in your agreement.|बॉम्बे हाई कोर्ट ने कहा है कि 20% बैंक गारंटी की सलाह है, मजबूरी नहीं। इसलिए इसे अपने करारनामे में लिखवाइए।|मुंबई उच्च न्यायालयाने म्हटले आहे की 20% बँक हमी ही शिफारस आहे, सक्ती नाही. म्हणून ती तुमच्या करारात लिहून घ्या.
c_meet|The meeting that chooses the builder|बिल्डर चुनने वाली मीटिंग|बिल्डर निवडणारी सभा
c_meetp|For {n} members: {q} must attend, and {y} must say yes.|{n} सदस्यों में: {q} का आना और {y} की हाँ ज़रूरी।|{n} सभासदांपैकी: {q} हजर आणि {y} जणांचा होकार हवा.
c_came|Members who came|कितने सदस्य आए|किती सभासद आले
c_yes|Members who said yes|कितनों ने हाँ कहा|किती जणांनी होकार दिला
c_good|Enough|काफ़ी है|पुरेसे
c_bad|Not enough|काफ़ी नहीं|अपुरे
c_date|Meeting date|मीटिंग की तारीख़|सभेची तारीख
c_notice|Send the notice by {d} (14 days before). Record the meeting on video.|नोटिस {d} तक भेजिए (14 दिन पहले)। मीटिंग का वीडियो बनाइए।|सूचना {d} पर्यंत पाठवा (14 दिवस आधी). सभेचे चित्रीकरण करा.
c_off|Compare offers|ऑफ़र मिलाइए|ऑफरची तुलना
c_offp|What an average flat gets over the builder's own promised time. Start with real published agreements, then add yours.|बिल्डर के अपने समय में एक औसत घर को क्या मिलेगा। असली छपे करारनामों से शुरू कीजिए, फिर अपने जोड़िए।|बिल्डरच्या स्वतःच्या मुदतीत सरासरी घराला काय मिळेल. खऱ्या प्रकाशित करारांपासून सुरू करा, मग तुमच्या जोडा.
c_addoff|Add an offer|ऑफ़र जोड़ें|ऑफर जोडा
c_name|Builder's name|बिल्डर का नाम|बिल्डरचे नाव
c_cash|Money per flat|हर घर को पैसा|प्रत्येक घराला पैसे
c_cover|Guarantee covers|गारंटी चलेगी|हमी पुरेल
c_time|Time|समय|मुदत
c_unk|flats not stated in the paper|काग़ज़ में घरों की संख्या नहीं|कागदात घरांची संख्या नाही
c_nog|No guarantee|गारंटी नहीं|हमी नाही
c_cash2|More money on paper means little if the guarantee is thin.|गारंटी कम हो तो काग़ज़ पर ज़्यादा पैसे का मतलब नहीं।|हमी कमी असेल तर कागदावरच्या जास्त पैशांना अर्थ नाही.
v_h|Before anyone leaves home|घर छोड़ने से पहले|घर सोडण्याआधी
v_p|Do not hand over the keys until all six are done.|जब तक छहों पूरे न हों, चाबी मत दीजिए।|सहाही पूर्ण होईपर्यंत चावी देऊ नका.
k_registered|Agreement is registered|करारनामा रजिस्टर हुआ|करार नोंदणीकृत झाला
k_guarantee|Bank guarantee is with the society|बैंक गारंटी सोसाइटी के पास है|बँक हमी सोसायटीकडे आहे
k_cc|Commencement certificate has come|कमेंसमेंट सर्टिफ़िकेट आ गया|कमेन्समेंट सर्टिफिकेट आले
k_cheques|Rent cheques are in every family's hands|किराये के चेक हर परिवार के पास हैं|भाड्याचे धनादेश प्रत्येक कुटुंबाकडे आहेत
k_paaa|Every member has a registered agreement for the new flat|हर सदस्य के नए घर का रजिस्टर्ड करार है|प्रत्येक सभासदाचा नव्या घराचा नोंदणीकृत करार आहे
k_photos|Photos and measured size of the old flat are saved|पुराने घर के फ़ोटो और नाप रखे हैं|जुन्या घराचे फोटो आणि माप जतन केले
v_go|All done. Families can move.|सब पूरा। परिवार जा सकते हैं।|सर्व पूर्ण. कुटुंबे जाऊ शकतात.
v_stop|{n} still open|{n} बाकी|{n} बाकी
v_why|In the Mulund case, families left in January 2020. The first permission to build came a year later.|मुलुंड के मामले में परिवार जनवरी 2020 में निकले। बनाने की पहली इजाज़त एक साल बाद आई।|मुलुंड प्रकरणात कुटुंबे जानेवारी 2020 मध्ये निघाली. बांधकामाची पहिली परवानगी वर्षभराने आली.
d_h|Important dates|ज़रूरी तारीख़ें|महत्त्वाच्या तारखा
d_agreed|Agreement signed|करारनामा हुआ|करार झाला
d_cc|Commencement certificate|कमेंसमेंट सर्टिफ़िकेट|कमेन्समेंट सर्टिफिकेट
d_handover|Families left their homes|परिवारों ने घर छोड़ा|कुटुंबांनी घर सोडले
d_keys|New keys given|नई चाबी मिली|नवी चावी मिळाली
b_h|Promised and real|वादा और सच|वचन आणि वास्तव
b_end|Promised by|वादा|वचन
b_hard|With extra time|अतिरिक्त समय के साथ|वाढीव मुदतीसह
b_late|{n} months late|{n} महीने देर|{n} महिने उशीर
b_left|{n} days left|{n} दिन बाकी|{n} दिवस बाकी
b_fine|Penalty so far|अब तक का जुर्माना|आतापर्यंतचा दंड
b_nofine|No penalty is written|कोई जुर्माना नहीं लिखा|दंड लिहिलेला नाही
b_nod|Add the time to finish and its start date to see this.|यह देखने के लिए समय और शुरू की तारीख़ डालिए।|हे पाहण्यासाठी मुदत आणि सुरुवातीची तारीख भरा.
b_st|Work stages|काम के पड़ाव|कामाचे टप्पे
g_demolish|Old building down|पुरानी बिल्डिंग गिरी|जुनी इमारत पाडली
g_permit|Permission to build|बनाने की इजाज़त|बांधकाम परवानगी
g_plinth|Base ready|नींव तैयार|पाया तयार
g_half|Half the floors|आधी मंज़िलें|अर्धे मजले
g_frame|Full frame|पूरा ढाँचा|पूर्ण सांगाडा
g_inside|Inside work|अंदर का काम|आतील काम
g_oc|Occupancy certificate|ऑक्युपेंसी सर्टिफ़िकेट|भोगवटा प्रमाणपत्र
b_both|Builder: {b}. Society: {c}.|बिल्डर: {b}। सोसाइटी: {c}।|बिल्डर: {b}. सोसायटी: {c}.
b_no|not said|नहीं बताया|सांगितले नाही
b_done|Mark done|पूरा दर्ज करें|पूर्ण नोंदवा
ph_h|Site photos|साइट के फ़ोटो|साइटचे फोटो
ph_p|Take one from the same spot every month. The date and a fingerprint are kept, so no one can swap it later.|हर महीने उसी जगह से एक लीजिए। तारीख़ और छाप रखी जाती है, ताकि बाद में कोई बदल न सके।|दर महिन्याला त्याच जागेवरून एक घ्या. तारीख आणि ठसा जतन होतो, त्यामुळे नंतर कुणी बदलू शकत नाही.
ph_add|Add a photo|फ़ोटो डालें|फोटो टाका
ph_none|No photos yet.|अभी कोई फ़ोटो नहीं।|अजून फोटो नाहीत.
x_h|What if the builder stops?|अगर बिल्डर रुक जाए?|बिल्डर थांबला तर?
x_g|Bank guarantee|बैंक गारंटी|बँक हमी
x_m|How long the work stops|काम कितने समय रुके|काम किती काळ थांबेल
x_r|The guarantee pays everyone's rent for {n} months. After that each family is short by {a}.|गारंटी सबका {n} महीने का किराया देगी। उसके बाद हर परिवार को {a} कम पड़ेगा।|हमी सर्वांचे {n} महिन्यांचे भाडे देईल. त्यानंतर प्रत्येक कुटुंबाला {a} कमी पडतील.
x_ok|The guarantee covers all {n} months.|गारंटी पूरे {n} महीने चलेगी।|हमी संपूर्ण {n} महिने पुरेल.
x_need|To be safe for {n} months, ask for {a}.|{n} महीने सुरक्षित रहने के लिए {a} माँगिए।|{n} महिने सुरक्षित राहण्यासाठी {a} मागा.
x_do|What to do, in this order|क्या करें, इसी क्रम में|काय करावे, याच क्रमाने
x1|Mark every missed payment here, so the record is complete.|हर छूटा पैसा यहाँ दर्ज कीजिए ताकि रिकॉर्ड पूरा रहे।|प्रत्येक चुकलेली रक्कम इथे नोंदवा, म्हणजे नोंद पूर्ण राहील.
x2|Send the letter from the File page and keep the receipt.|फ़ाइल पेज से चिट्ठी भेजिए और रसीद रखिए।|फाइल पानावरून पत्र पाठवा आणि पोच ठेवा.
x3|Call a general meeting. Check the clause on using the guarantee.|आम सभा बुलाइए। गारंटी इस्तेमाल करने की धारा देखिए।|सर्वसाधारण सभा बोलवा. हमी वापरण्याचे कलम पाहा.
x4|Take the evidence file to a lawyer. Courts have let societies bring in a new builder.|सबूत की फ़ाइल वकील को दीजिए। अदालतों ने सोसाइटी को नया बिल्डर लाने दिया है।|पुराव्याची फाइल वकिलाकडे न्या. न्यायालयांनी सोसायट्यांना नवा बिल्डर आणू दिला आहे.
q_oc|Ask to see the occupancy certificate before you take the keys.|चाबी लेने से पहले ऑक्युपेंसी सर्टिफ़िकेट माँगिए।|चावी घेण्याआधी भोगवटा प्रमाणपत्र मागा.
q_ocy|The occupancy certificate is marked.|ऑक्युपेंसी सर्टिफ़िकेट दर्ज है।|भोगवटा प्रमाणपत्राची नोंद आहे.
q_h|Is the new flat as big as promised?|क्या नया घर वादे जितना बड़ा है?|नवे घर वचनाइतके मोठे आहे का?
q_m|Carpet area you measured (sq ft)|आपका नापा कारपेट एरिया (वर्ग फुट)|तुम्ही मोजलेले चटई क्षेत्र (चौ. फूट)
q_p|Promised {a} sq ft|वादा {a} वर्ग फुट|वचन {a} चौ. फूट
q_less|{n} sq ft smaller|{n} वर्ग फुट कम|{n} चौ. फूट कमी
q_pay|At the agreed rate that is {a}.|तय दर से {a} बनता है।|ठरलेल्या दराने {a} होतात.
q_fine|The size is right.|साइज़ सही है।|क्षेत्रफळ बरोबर आहे.
q_na|The agreement gives no size to compare with.|मिलाने के लिए करारनामे में साइज़ नहीं है।|ताडण्यासाठी करारात क्षेत्रफळ नाही.
q_old|Your old flat's area is needed first.|पहले पुराने घर का एरिया चाहिए।|आधी जुन्या घराचे क्षेत्रफळ हवे.
n_h|Things to fix|ठीक करने की चीज़ें|दुरुस्त करायच्या गोष्टी
n_ph|Bathroom tap leaks|बाथरूम का नल टपकता है|बाथरूमचा नळ गळतो
n_none|Nothing reported.|कुछ नहीं बताया गया।|काहीही नोंदवलेले नाही.
n_open|Open|बाकी|बाकी
n_said|Builder says fixed|बिल्डर कहता है ठीक हुआ|बिल्डर म्हणतो दुरुस्त झाले
n_done|Fixed|ठीक हुआ|दुरुस्त
n_fix|I fixed it|मैंने ठीक किया|मी दुरुस्त केले
n_yes|Yes, fixed|हाँ, ठीक है|हो, दुरुस्त
n_not|No, still there|नहीं, अभी भी है|नाही, अजून आहे
f_h|Evidence file|सबूत की फ़ाइल|पुराव्याची फाइल
f_p|Every promise, payment, date and photo in one paper, with a fingerprint that shows if anything was changed later.|हर वादा, पैसा, तारीख़ और फ़ोटो एक काग़ज़ में, ऐसी छाप के साथ जो बाद का बदलाव पकड़ ले।|प्रत्येक वचन, रक्कम, तारीख आणि फोटो एका कागदात, नंतर बदल केल्यास दाखवणाऱ्या ठशासह.
f_open|Open the file|फ़ाइल खोलें|फाइल उघडा
f_let|Letter to the builder|बिल्डर को चिट्ठी|बिल्डरला पत्र
f_letp|Written from the figures here. Read it with a lawyer before you send it.|यहाँ के आँकड़ों से लिखी। भेजने से पहले वकील के साथ पढ़िए।|इथल्या आकड्यांवरून लिहिलेले. पाठवण्याआधी वकिलासोबत वाचा.
f_leto|Open the letter|चिट्ठी खोलें|पत्र उघडा
f_cal|Add rent dates to my calendar|किराये की तारीख़ें कैलेंडर में डालें|भाड्याच्या तारखा कॅलेंडरमध्ये टाका
f_links|Links to share|भेजने वाले लिंक|पाठवायच्या लिंक
f_linksp|Each flat has its own private link. A family sees its own money, not its neighbours'.|हर घर का अपना निजी लिंक है। परिवार सिर्फ़ अपना पैसा देखता है, पड़ोसियों का नहीं।|प्रत्येक घराची स्वतःची खासगी लिंक आहे. कुटुंबाला फक्त स्वतःचे पैसे दिसतात, शेजाऱ्यांचे नाही.
f_send|Send on WhatsApp|WhatsApp पर भेजें|WhatsApp वर पाठवा
f_copy|Copy link|लिंक कॉपी करें|लिंक कॉपी करा
f_pract|Links work in a saved building. This is the practice one.|लिंक सहेजी बिल्डिंग में चलते हैं। यह अभ्यास वाली है।|लिंक जतन केलेल्या इमारतीत चालतात. ही सरावाची आहे.
f_hist|History|इतिहास|इतिहास
f_whole|No line has been changed. {n} entries.|कोई लाइन नहीं बदली गई। {n} प्रविष्टियाँ।|एकही ओळ बदललेली नाही. {n} नोंदी.
f_broke|A line in this history was changed after it was written.|इस इतिहास की कोई लाइन बाद में बदली गई है।|या इतिहासातील ओळ नंतर बदलली आहे.
t_h|Messages|संदेश|संदेश
t_ph|Write a message|संदेश लिखें|संदेश लिहा
t_c|To the committee|कमेटी को|कमिटीला
t_all|To everyone|सबको|सर्वांना
t_b|To the builder|बिल्डर को|बिल्डरला
t_send|Send|भेजें|पाठवा
s_home|My home|मेरा घर|माझे घर
s_desk|Desk|डेस्क|डेस्क
hm_h|Your home, in one place|आपका घर, एक जगह|तुमचे घर, एका जागी
hm_p|What is due to you, the papers to keep, and anything you want answered.|आपका बाकी पैसा, रखने वाले काग़ज़, और जो भी आप पूछना चाहें।|तुमचे बाकी पैसे, ठेवायचे कागद, आणि जे विचारायचे ते.
hm_left|Not marked as received|प्राप्त नहीं|मिळाले नाही
hm_late|Months late|महीनों की देरी|महिने उशीर
hm_next|Next payment|अगला भुगतान|पुढील रक्कम
hm_area|New flat promised|वादा किया नया घर|वचन दिलेले नवे घर
hm_rera|Builder's RERA number: {n}|बिल्डर का RERA नंबर: {n}|बिल्डरचा RERA क्रमांक: {n}
hm_ask|Ask your committee about these|इनके बारे में कमेटी से पूछिए|याबद्दल कमिटीला विचारा
pp_h|Papers to keep yourself|अपने पास रखने वाले काग़ज़|स्वतःकडे ठेवायचे कागद
pp_p|Tick what you have. Only you and the committee see this.|जो आपके पास है उस पर टिक कीजिए। यह सिर्फ़ आप और कमेटी देखते हैं।|जे तुमच्याकडे आहे त्यावर खूण करा. हे फक्त तुम्ही आणि कमिटी पाहतात.
pp_n|{n} of 5 papers|5 में से {n} काग़ज़|5 पैकी {n} कागद
pp_paaa|Your own agreement for the new flat, registered|नए घर के लिए आपका अपना करारनामा, रजिस्टर्ड|नव्या घरासाठी तुमचा स्वतःचा करार, नोंदणीकृत
pp_paaap|Called the permanent alternate accommodation agreement. The 2019 directions say it must be registered, and that families leave only after it is (points 18.4 and 18.8).|इसे स्थायी वैकल्पिक आवास करारनामा कहते हैं। 2019 के निर्देश कहते हैं कि यह रजिस्टर्ड हो, और परिवार इसके बाद ही घर छोड़ें (बिंदु 18.4 और 18.8)।|याला कायमस्वरूपी पर्यायी निवास करार म्हणतात. 2019 चे निर्देश सांगतात की तो नोंदणीकृत असावा, आणि कुटुंबांनी त्यानंतरच घर सोडावे (मुद्दे 18.4 आणि 18.8).
pp_allot|A letter naming your new flat|आपके नए घर का नाम लिखा पत्र|तुमच्या नव्या घराचे नाव असलेले पत्र
pp_allotp|Its number, floor and carpet area. The agreement must state the carpet area clearly (point 18.6).|उसका नंबर, मंज़िल और कारपेट एरिया। करारनामे में कारपेट एरिया साफ़ लिखा होना चाहिए (बिंदु 18.6)।|त्याचा क्रमांक, मजला आणि कार्पेट एरिया. करारात कार्पेट एरिया स्पष्ट लिहिलेला असावा (मुद्दा 18.6).
pp_consent|A copy of your written consent|आपकी लिखित सहमति की कॉपी|तुमच्या लेखी संमतीची प्रत
pp_consentp|The society collects written consent from members who voted yes (point 12). Keep a copy.|सोसाइटी हाँ कहने वाले सदस्यों से लिखित सहमति लेती है (बिंदु 12)। एक कॉपी रखिए।|सोसायटी होकार देणाऱ्या सभासदांची लेखी संमती घेते (मुद्दा 12). एक प्रत ठेवा.
pp_transit|The rent agreement for the home you moved to|जिस घर में आप गए उसका किराया करार|तुम्ही गेलात त्या घराचा भाडे करार
pp_transitp|It shows the rent you really pay, which you can write in Rent.|इससे आपका असली किराया दिखता है, जो आप किराया में लिख सकते हैं।|त्यात तुम्ही खरे भरत असलेले भाडे दिसते, जे तुम्ही भाडे मध्ये लिहू शकता.
pp_share|Your society share certificate|सोसाइटी का शेयर सर्टिफ़िकेट|सोसायटीचे शेअर प्रमाणपत्र
pp_sharep|It shows you are a member. Keep the original safe.|इससे पता चलता है कि आप सदस्य हैं। असली सँभालकर रखिए।|यावरून तुम्ही सभासद आहात हे दिसते. मूळ प्रत जपून ठेवा.
is_h|Ask for an answer|जवाब माँगिए|उत्तर मागा
is_p|The builder and the committee see it and answer here. Neighbours do not.|बिल्डर और कमेटी इसे देखते हैं और यहीं जवाब देते हैं। पड़ोसी नहीं देखते।|बिल्डर आणि कमिटी हे पाहतात आणि इथेच उत्तर देतात. शेजारी पाहत नाहीत.
is_rent|Rent|किराया|भाडे
is_papers|Papers|काग़ज़|कागद
is_work|The work|काम|काम
is_repair|Repairs|मरम्मत|दुरुस्ती
is_other|Something else|कुछ और|इतर
is_ph|What is wrong, with dates if you have them|क्या गड़बड़ है, तारीख़ों के साथ अगर हों|काय चुकले आहे, तारखा असल्यास त्यासह
is_open|Waiting for an answer|जवाब बाकी|उत्तर बाकी
is_answered|Answered|जवाब आया|उत्तर आले
is_closed|Sorted|सुलझ गया|मिटले
is_close|This is sorted|यह सुलझ गया|हे मिटले
is_again|Not sorted|नहीं सुलझा|मिटले नाही
is_reply|Answer|जवाब|उत्तर
is_none|Nothing asked yet.|अभी कुछ नहीं पूछा।|अजून काही विचारले नाही.
dk_h|Builder desk|बिल्डर डेस्क|बिल्डर डेस्क
dk_p|Pay, show it, and answer families in one place. A payment counts only when the family or the committee confirms it.|भुगतान कीजिए, दिखाइए, और परिवारों को एक जगह जवाब दीजिए। भुगतान तभी गिना जाता है जब परिवार या कमेटी पुष्टि करे।|पैसे द्या, दाखवा आणि कुटुंबांना एका जागी उत्तर द्या. कुटुंब किंवा कमिटीने खात्री केल्यावरच रक्कम मोजली जाते.
dk_rec|Your record so far|अब तक का आपका रिकॉर्ड|आतापर्यंतची तुमची नोंद
dk_on|On time|समय पर|वेळेवर
dk_late|Late|देर से|उशिरा
dk_no|Did not come|नहीं आया|आले नाही
dk_wait|Waiting for families|परिवारों की पुष्टि बाकी|कुटुंबांची खात्री बाकी
dk_all|Paid every family for one month|सभी परिवारों को एक महीने का भुगतान|सर्व कुटुंबांना एका महिन्याचे पैसे
dk_allp|One bank reference for the whole month. Each family then sees it and confirms.|पूरे महीने के लिए एक बैंक रेफ़रेंस। फिर हर परिवार इसे देखकर पुष्टि करता है।|पूर्ण महिन्यासाठी एक बँक संदर्भ. मग प्रत्येक कुटुंब ते पाहून खात्री करते.
dk_month|Month|महीना|महिना
dk_paid|Paid on|भुगतान की तारीख़|दिल्याची तारीख
dk_ref|Bank reference|बैंक रेफ़रेंस|बँक संदर्भ
dk_go|Tell every family|सब परिवारों को बताइए|सर्व कुटुंबांना कळवा
dk_noopen|No month is open for everyone.|कोई महीना सबके लिए खुला नहीं है।|कोणताही महिना सर्वांसाठी उघडा नाही.
dk_waith|Waiting for a family to confirm|परिवार की पुष्टि बाकी|कुटुंबाची खात्री बाकी
dk_iss|Questions from families|परिवारों के सवाल|कुटुंबांचे प्रश्न
dk_rera|RERA registration|RERA रजिस्ट्रेशन|RERA नोंदणी
dk_rerap|Families can look it up on the state RERA website. The 2019 directions ask that a shortlisted builder has at least one project registered with MahaRERA (point 17).|परिवार इसे राज्य RERA वेबसाइट पर देख सकते हैं। 2019 के निर्देश कहते हैं कि चुने गए बिल्डर का कम से कम एक प्रोजेक्ट MahaRERA में रजिस्टर्ड हो (बिंदु 17)।|कुटुंबे हे राज्य RERA संकेतस्थळावर पाहू शकतात. 2019 चे निर्देश सांगतात की निवडलेल्या बिल्डरचा किमान एक प्रकल्प MahaRERA कडे नोंदणीकृत असावा (मुद्दा 17).
dk_rerano|Registration number|रजिस्ट्रेशन नंबर|नोंदणी क्रमांक
lg_saidall|Builder says one month went to {n} families, ref {ref}|बिल्डर के अनुसार एक महीने का पैसा {n} परिवारों को गया, रेफ़ {ref}|बिल्डरनुसार एका महिन्याचे पैसे {n} कुटुंबांना गेले, संदर्भ {ref}
lg_doc|Papers list updated|काग़ज़ों की सूची बदली|कागदांची यादी बदलली
lg_issue|Asked: {text}|पूछा: {text}|विचारले: {text}
lg_reply|Answered: {reply}|जवाब: {reply}|उत्तर: {reply}
lg_close|Question closed or opened again: {text}|सवाल बंद या फिर खोला: {text}|प्रश्न बंद किंवा पुन्हा उघडला: {text}
lg_rera|RERA number: {no}|RERA नंबर: {no}|RERA क्रमांक: {no}
cs_h|Steps before signing|करारनामे से पहले के क़दम|करारापूर्वीचे टप्पे
cs_p|In the order the 2019 directions set. The committee fills in each date, and every family sees it.|2019 के निर्देशों के क्रम में। कमेटी हर तारीख़ भरती है, और हर परिवार उसे देखता है।|2019 च्या निर्देशांच्या क्रमाने. कमिटी प्रत्येक तारीख भरते, आणि प्रत्येक कुटुंबाला ती दिसते.
cs_sgm|Special general meeting held|विशेष आम सभा हुई|विशेष सर्वसाधारण सभा झाली
cs_pmc|Project consultant appointed|प्रोजेक्ट सलाहकार नियुक्त|प्रकल्प सल्लागार नेमला
cs_report|Consultant's report given|सलाहकार की रिपोर्ट मिली|सल्लागाराचा अहवाल मिळाला
cs_tender|Tenders opened|टेंडर खुले|निविदा उघडल्या
cs_officer|Registrar's officer appointed|रजिस्ट्रार का अधिकारी नियुक्त|निबंधकांचा अधिकारी नेमला
cs_chosen|Builder chosen at the meeting|मीटिंग में बिल्डर चुना गया|सभेत बिल्डर निवडला
cs_signed|Agreement signed|करारनामा हुआ|करार झाला
cs_due|Due by {d}|{d} तक होना चाहिए|{d} पर्यंत व्हावे
cs_late|Was due by {d}|{d} तक होना था|{d} पर्यंत व्हायला हवे होते
lg_step|Step: {k}, {d}|क़दम: {k}, {d}|टप्पा: {k}, {d}
ch_btn|Ask Vachan|वचन से पूछें|वचनला विचारा
ch_h|Ask about redevelopment|पुनर्विकास के बारे में पूछिए|पुनर्विकासाबद्दल विचारा
ch_p|Ask anything about the steps of redevelopment. Answers come from the Maharashtra government's directions of 2019 and real court cases, with the point they come from.|पुनर्विकास के किसी भी क़दम के बारे में पूछिए। जवाब महाराष्ट्र सरकार के 2019 के निर्देशों और असली अदालती मामलों से आते हैं, बिंदु के साथ।|पुनर्विकासाच्या कोणत्याही टप्प्याबद्दल विचारा. उत्तरे महाराष्ट्र सरकारच्या 2019 च्या निर्देशांतून आणि खऱ्या न्यायालयीन प्रकरणांतून येतात, मुद्द्यासह.
ch_ph|For example: how many members must agree?|जैसे: कितने सदस्यों की हाँ चाहिए?|उदा.: किती सभासदांची संमती लागते?
ch_1|How many members must agree?|कितने सदस्यों की हाँ चाहिए?|किती सभासदांची संमती लागते?
ch_2|When should we move out?|हमें घर कब छोड़ना चाहिए?|आम्ही घर कधी सोडावे?
ch_3|What must the agreement say?|करारनामे में क्या लिखा होना चाहिए?|करारात काय लिहिलेले असावे?
ch_src|Point {p} of the 2019 directions|2019 के निर्देशों का बिंदु {p}|2019 च्या निर्देशांचा मुद्दा {p}
ch_read|Read them|पढ़िए|वाचा
ch_ai|Written by AI from these rules. Check the point.|इन नियमों से AI ने लिखा। बिंदु देख लीजिए।|या नियमांवरून AI ने लिहिले. मुद्दा तपासा.
ch_err|Vachan could not answer just now. Try again.|वचन अभी जवाब नहीं दे पाया। फिर कोशिश कीजिए।|वचन आत्ता उत्तर देऊ शकले नाही. पुन्हा प्रयत्न करा.
a_h|Ask Vachan|वचन से पूछें|वचनला विचारा
a_ph|How much is still due to me?|मेरा कितना पैसा बाकी है?|माझे किती पैसे बाकी आहेत?
a_1|How much is still due?|कितना पैसा बाकी है?|किती पैसे बाकी आहेत?
a_2|When will the new building be ready?|नई बिल्डिंग कब बनेगी?|नवीन इमारत कधी पूर्ण होईल?
a_3|What if the builder stops?|अगर बिल्डर रुक जाए तो?|बिल्डर थांबला तर?
a_mic|Speak|बोलिए|बोला
a_hear|Listening|सुन रहा हूँ|ऐकत आहे
a_say|Read aloud|पढ़कर सुनाएँ|वाचून दाखवा
a_ai|Written by AI from the promises above. Check the clause.|ऊपर के वादों से AI ने लिखा। धारा देख लीजिए।|वरील वचनांवरून AI ने लिहिले. कलम पाहून घ्या.
map|Find your building|अपनी बिल्डिंग ढूँढिए|तुमची इमारत शोधा
st_h|Open your building|अपनी बिल्डिंग खोलिए|तुमची इमारत उघडा
st_1|Practise with a real agreement|असली करारनामे के साथ अभ्यास|खऱ्या करारासह सराव
st_1p|The promises come from a published agreement. No payments are filled in, because nobody's real payments are ours to show. You mark them and watch the windows.|वादे एक छपे करारनामे से हैं। कोई पैसा भरा नहीं है, क्योंकि किसी के असली पैसे दिखाना हमारा काम नहीं। आप दर्ज कीजिए और खिड़कियाँ देखिए।|वचने प्रकाशित करारातील आहेत. पैसे भरलेले नाहीत, कारण कुणाचे खरे व्यवहार दाखवणे आमचे काम नाही. तुम्ही नोंदवा आणि खिडक्या पाहा.
p_real|A real society. Dates and terms are from {n}. Anything you enter stays on this device.|असली सोसाइटी। तारीख़ें और शर्तें यहाँ से हैं: {n}। आप जो भरें वह इसी फ़ोन में रहता है।|खरी सोसायटी. तारखा आणि अटी यातून आहेत: {n}. तुम्ही भरलेले याच फोनवर राहते.
st_due|The court paper records {a} unpaid, about {b} per home.|अदालती काग़ज़ में {a} बकाया दर्ज है, हर घर का क़रीब {b}।|न्यायालयीन कागदात {a} थकबाकी नोंद आहे, प्रत्येक घराचे सुमारे {b}.
st_npen|The court paper does not give a monthly penalty|अदालती काग़ज़ में मासिक जुर्माना नहीं दिया|न्यायालयीन कागदात मासिक दंड दिलेला नाही
st_c|Look at a real society|असली सोसाइटी देखिए|खरी सोसायटी पाहा
st_cp|Dates and sums are from the court papers. Flat numbers are only 1, 2, 3, because the papers do not list them.|तारीख़ें और रकमें अदालती काग़ज़ों से हैं। घर नंबर सिर्फ़ 1, 2, 3 हैं, क्योंकि काग़ज़ों में सूची नहीं है।|तारखा आणि रकमा न्यायालयीन कागदांतून आहेत. घर क्रमांक फक्त 1, 2, 3 आहेत, कारण कागदांत यादी नाही.
st_2|Start our own building|अपनी बिल्डिंग शुरू करें|आपली इमारत सुरू करा
st_2p|For the committee. Families and the builder get their own links.|कमेटी के लिए। परिवारों और बिल्डर को अपने लिंक मिलते हैं।|कमिटीसाठी. कुटुंबांना आणि बिल्डरला स्वतःच्या लिंक मिळतात.
st_3|I have a link|मेरे पास लिंक है|माझ्याकडे लिंक आहे
st_name|Building or society name|बिल्डिंग या सोसाइटी का नाम|इमारत किंवा सोसायटीचे नाव
st_place|Area|इलाक़ा|परिसर
st_fl|Floors|मंज़िलें|मजले
st_per|Homes on each floor|हर मंज़िल पर घर|प्रत्येक मजल्यावर घरे
st_sq|Usual carpet area now (sq ft)|अभी का आम कारपेट एरिया (वर्ग फुट)|सध्याचे साधारण चटई क्षेत्र (चौ. फूट)
st_left|When did families leave?|परिवार कब निकले?|कुटुंबे कधी निघाली?
st_not|Not yet|अभी नहीं|अजून नाही
st_go|Make the building|बिल्डिंग बनाएँ|इमारत तयार करा
st_mine|Your buildings on this device|इस डिवाइस पर आपकी बिल्डिंगें|या उपकरणावरील तुमच्या इमारती
st_paper|Which agreement?|कौन सा करारनामा?|कोणता करार?
p_banner|Practice building. Promises are from the published agreement of {n}. Payments are only what you enter.|अभ्यास की बिल्डिंग। वादे {n} के छपे करारनामे से। पैसे सिर्फ़ वही जो आप डालें।|सरावाची इमारत. वचने {n} च्या प्रकाशित करारातील. पैसे फक्त तुम्ही भराल तेच.
p_src|See the published paper|छपा काग़ज़ देखें|प्रकाशित कागद पाहा
p_you|You are looking as|आप इस रूप में देख रहे हैं|तुम्ही या भूमिकेत पाहत आहात
off|You are offline. Nothing was changed.|आप ऑफ़लाइन हैं। कुछ नहीं बदला।|तुम्ही ऑफलाइन आहात. काहीही बदलले नाही.
from_cc|from the commencement certificate|कमेंसमेंट सर्टिफ़िकेट से|कमेन्समेंट सर्टिफिकेटपासून
from_ho|from leaving home|घर छोड़ने से|घर सोडल्यापासून
only_c|The committee fills this in.|यह कमेटी भरती है।|हे कमिटी भरते.
adv|Vachan keeps records and does sums. It is not a lawyer.|वचन रिकॉर्ड रखता है और हिसाब करता है। यह वकील नहीं है।|वचन नोंदी ठेवते आणि हिशोब करते. ते वकील नाही.
tr_w|Walk me through it|मुझे पूरा करके दिखाएँ|मला पूर्ण करून दाखवा
tr_wp|Seven steps, about three minutes. You play the committee, a family and the builder, in the order real life goes.|सात क़दम, करीब तीन मिनट। आप कमेटी, एक परिवार और बिल्डर बनते हैं, उसी क्रम में जैसे असल में होता है।|सात पावले, सुमारे तीन मिनिटे. तुम्ही कमिटी, एक कुटुंब आणि बिल्डर बनता, प्रत्यक्षात होते त्याच क्रमाने.
tr_end_w|That is the whole loop. To do it for your own building, go back and press Set up my building.|यही पूरा चक्र है। अपनी बिल्डिंग के लिए, पीछे जाकर मेरी बिल्डिंग जोड़ें दबाएँ।|हेच पूर्ण चक्र आहे. आपल्या इमारतीसाठी, मागे जाऊन माझी इमारत जोडा दाबा.
tr_short|Or a short tour of one side|या किसी एक पक्ष का छोटा टूर|किंवा एका बाजूची छोटी फेरी
tr_here|Take me there|मुझे वहाँ ले चलें|मला तिथे न्या
tr_w1|Add the agreement|करारनामा जोड़ें|करार जोडा
tr_w1h|You are the committee. Press Paste lines from this agreement, then press Read it. Vachan finds each promise and the clause it is in.|आप कमेटी हैं। इस करारनामे की PDF की लाइनें चिपकाएँ दबाएँ, फिर पढ़ें दबाएँ। Vachan हर वादा और उसकी धारा ढूँढता है।|तुम्ही कमिटी आहात. या कराराच्या PDF मधील ओळी चिकटवा दाबा, मग वाचा दाबा. Vachan प्रत्येक वचन आणि त्याचे कलम शोधते.
tr_w2|Check one promise|एक वादा जाँचें|एक वचन तपासा
tr_w2h|Look at a promise Vachan just found. If the figure matches the quoted words, press This is right. Only checked promises count.|Vachan का अभी ढूँढा एक वादा देखें। अगर रकम उद्धृत शब्दों से मिलती है, तो यह सही है दबाएँ। सिर्फ़ जाँचे वादे गिने जाते हैं।|Vachan ने आत्ता शोधलेले एक वचन पाहा. रक्कम उद्धृत शब्दांशी जुळत असेल तर हे बरोबर आहे दाबा. फक्त तपासलेली वचने मोजली जातात.
tr_w3|Tick what is in hand before families leave|घर छोड़ने से पहले जो हाथ में है उस पर टिक करें|घर सोडण्यापूर्वी जे हातात आहे त्यावर खूण करा
tr_w3h|In Move out, tick one of the six checks, like the bank guarantee. The ready-to-leave sign waits until all six are ticked.|घर छोड़ना टैब में छह जाँचों में से एक पर टिक करें, जैसे बैंक गारंटी। घर छोड़ने का संकेत तब तक रुका रहता है जब तक छहों पर टिक न हो।|घर सोडणे टॅबमध्ये सहा तपासण्यांपैकी एकावर खूण करा, जसे बँक हमी. घर सोडण्याचा संकेत सहाही खुणा होईपर्यंत थांबतो.
tr_w4|See it as a family|परिवार बनकर देखें|कुटुंब म्हणून पाहा
tr_w4h|You are now one family. On any month, press It came or Did not come. Your window on the building lights up or goes dark.|अब आप एक परिवार हैं। किसी भी महीने पर मिल गया या नहीं आया दबाएँ। बिल्डिंग पर आपकी खिड़की जलती या बुझती है।|आता तुम्ही एक कुटुंब आहात. कोणत्याही महिन्यावर मिळाले किंवा आले नाही दाबा. इमारतीवरची तुमची खिडकी उजळते किंवा अंधारते.
tr_w5|Ask Vachan a question|Vachan से सवाल पूछें|Vachan ला प्रश्न विचारा
tr_w5h|Type a question, like When does our rent go up? The answer names the clause it comes from.|कोई सवाल लिखें, जैसे हमारा किराया कब बढ़ेगा? जवाब बताता है कि वह किस धारा से है।|एखादा प्रश्न लिहा, जसे आमचे भाडे कधी वाढेल? उत्तर सांगते की ते कोणत्या कलमातून आहे.
tr_w6|Be the builder: say a payment went out|बिल्डर बनें: बताएँ कि भुगतान गया|बिल्डर बना: पैसे पाठवल्याचे सांगा
tr_w6h|You are now the builder. Press I paid this on a month and type the bank reference. The family still has to say it came.|अब आप बिल्डर हैं। किसी महीने पर मैंने दे दिया दबाएँ और बैंक रेफ़रेंस लिखें। मिला या नहीं, यह परिवार ही बताएगा।|आता तुम्ही बिल्डर आहात. एखाद्या महिन्यावर मी दिले दाबा आणि बँक संदर्भ लिहा. मिळाले की नाही हे कुटुंबच सांगेल.
tr_w7|Open the evidence file|सबूत की फ़ाइल खोलें|पुराव्याची फाइल उघडा
tr_w7h|Back as the committee. In File, press Open the file. It is the dated record you would take to a lawyer or the registrar.|फिर से कमेटी। फ़ाइल टैब में फ़ाइल खोलें दबाएँ। यह तारीख़ वाला रिकॉर्ड है जो आप वकील या रजिस्ट्रार के पास ले जाएँगे।|पुन्हा कमिटी. फाइल टॅबमध्ये फाइल उघडा दाबा. ही तारखांसह नोंद आहे जी तुम्ही वकील किंवा निबंधकांकडे न्याल.
w_lead|Three ways in. Pick the one that fits you.|शुरू करने के तीन रास्ते। जो आप पर लागू हो, वह चुनें।|सुरू करण्याचे तीन मार्ग. तुम्हाला लागू होणारा निवडा.
w_1|Set up my building|मेरी बिल्डिंग जोड़ें|माझी इमारत जोडा
w_1p|For the committee, or any member who has the agreement. About five minutes.|कमेटी के लिए, या किसी भी सदस्य के लिए जिसके पास करारनामा है। करीब पाँच मिनट।|कमिटीसाठी, किंवा करार असलेल्या कोणत्याही सभासदासाठी. सुमारे पाच मिनिटे.
w_2|See a demo first|पहले डेमो देखें|आधी डेमो पाहा
w_2p|Real societies from court papers, in five states. One tap opens one.|अदालती काग़ज़ों से असली सोसाइटी, पाँच राज्यों में। एक टैप में खुलती है।|न्यायालयीन कागदांतील खऱ्या सोसायट्या, पाच राज्यांत. एका टॅपमध्ये उघडते.
w_3|I got a link|मुझे लिंक मिला है|मला लिंक मिळाली आहे
w_3p|Families and the builder open the link the committee sent them.|परिवार और बिल्डर वह लिंक खोलते हैं जो कमेटी ने भेजा।|कुटुंबे आणि बिल्डर कमिटीने पाठवलेली लिंक उघडतात.
w_3x|Open the link on your phone. It goes straight to your own flat, and only yours. Lost it? Ask the committee to send it again. They find it under File, Links to share.|अपने फ़ोन पर लिंक खोलें। वह सीधे आपके अपने घर पर ले जाता है, सिर्फ़ आपके। खो गया? कमेटी से दोबारा भेजने को कहें। उन्हें यह फ़ाइल, भेजने वाले लिंक में मिलेगा।|आपल्या फोनवर लिंक उघडा. ती थेट तुमच्या स्वतःच्या घरावर जाते, फक्त तुमच्या. हरवली? कमिटीला पुन्हा पाठवायला सांगा. त्यांना ती फाइल, पाठवायच्या लिंकमध्ये मिळेल.
w_how|What happens next|आगे क्या होता है|पुढे काय होते
w_how1|Find your building and make it here|अपनी बिल्डिंग ढूँढें और यहाँ बनाएँ|आपली इमारत शोधा आणि इथे तयार करा
w_how2|Add your agreement: the PDF or its text|अपना करारनामा जोड़ें: PDF या उसका टेक्स्ट|आपला करार जोडा: PDF किंवा त्याचा मजकूर
w_how3|Check each promise Vachan finds|Vachan के ढूँढे हर वादे को जाँचें|Vachan ने शोधलेले प्रत्येक वचन तपासा
w_how4|Send each family and the builder its own link|हर परिवार और बिल्डर को उसका अपना लिंक भेजें|प्रत्येक कुटुंबाला आणि बिल्डरला त्यांची स्वतःची लिंक पाठवा
w_howp|Inside your building, Vachan shows these steps again and ticks each one when it is done.|आपकी बिल्डिंग के अंदर Vachan ये क़दम फिर दिखाता है और हर क़दम पूरा होने पर टिक करता है।|तुमच्या इमारतीत Vachan ही पावले पुन्हा दाखवते आणि प्रत्येक पूर्ण झाल्यावर खूण करते.
w_find|Find your building|अपनी बिल्डिंग ढूँढें|आपली इमारत शोधा
w_findp|Type its name, street or area. Pick it from the list, or just fill in the boxes below.|उसका नाम, गली या इलाक़ा लिखें। सूची से चुनें, या नीचे के ख़ाने ख़ुद भरें।|तिचे नाव, रस्ता किंवा परिसर लिहा. यादीतून निवडा, किंवा खालील रकाने स्वतः भरा.
w_findn|Nothing found. Fill in the boxes below instead.|कुछ नहीं मिला। नीचे के ख़ाने ख़ुद भरें।|काहीच सापडले नाही. खालील रकाने स्वतः भरा.
w_make|Create my building|मेरी बिल्डिंग बनाएँ|माझी इमारत तयार करा
dm_h|Demo buildings across India|पूरे भारत की डेमो बिल्डिंगें|संपूर्ण भारतातील डेमो इमारती
dm_p|Each one is a real society from a public court paper or news report. A demo keeps only what the paper says, and what you try stays on this device.|हर एक किसी सार्वजनिक अदालती काग़ज़ या ख़बर से असली सोसाइटी है। डेमो में सिर्फ़ वही है जो काग़ज़ में लिखा है, और आप जो आज़माते हैं वह इसी डिवाइस पर रहता है।|प्रत्येक इमारत सार्वजनिक न्यायालयीन कागद किंवा वृत्तातील खरी सोसायटी आहे. डेमोत फक्त कागदात जे आहे तेच असते, आणि तुम्ही जे करून पाहता ते याच उपकरणावर राहते.
dm_full|Full walk-through, all three sides|पूरा अभ्यास, तीनों पक्ष|पूर्ण सराव, तिन्ही बाजू
dm_fullp|A real published agreement from Navi Mumbai. You add it, check it, and play each side.|नवी मुंबई का एक असली छपा करारनामा। आप उसे जोड़ते, जाँचते और हर पक्ष बनते हैं।|नवी मुंबईचा एक खरा प्रकाशित करार. तुम्ही तो जोडता, तपासता आणि प्रत्येक बाजू बनता.
dm_open|Open demo|डेमो खोलें|डेमो उघडा
dm_choose|Shows: the members' vote, checked against that state's rule|दिखाता है: सदस्यों का मत, उस राज्य के नियम से जाँचा हुआ|दाखवते: सभासदांचे मत, त्या राज्याच्या नियमाशी तपासलेले
dm_sign|Shows: which promises were never written down|दिखाता है: कौन से वादे कभी लिखे ही नहीं गए|दाखवते: कोणती वचने कधी लिहिलीच गेली नाहीत
dm_build|Shows: how late it is, and what is owed|दिखाता है: कितनी देर हो चुकी है, और कितना बकाया है|दाखवते: किती उशीर झाला आहे, आणि किती थकले आहे
sy_h|What happened, from the paper|क्या हुआ, काग़ज़ के अनुसार|काय घडले, कागदानुसार
sy_src|Read the source|स्रोत पढ़ें|स्रोत वाचा
c_meetl|For {n} members, {y} must say yes. This state's rule asks for {p} of all members.|{n} सदस्यों में {y} की हाँ ज़रूरी। इस राज्य का नियम सभी सदस्यों में {p} माँगता है।|{n} सभासदांपैकी {y} जणांचा होकार हवा. या राज्याचा नियम सर्व सभासदांपैकी {p} मागतो.
gd_h|Set up your building|अपनी बिल्डिंग तैयार करें|आपली इमारत तयार करा
gd_of|{a} of {b} done|{b} में से {a} पूरे|{b} पैकी {a} पूर्ण
gd_hide|Hide these steps|ये क़दम छिपाएँ|ही पावले लपवा
gd_show|Show the setup steps|तैयारी के क़दम दिखाएँ|तयारीची पावले दाखवा
gd_go|Do it now|अभी करें|आत्ता करा
gd_all|Your building is set up. Each family's window lights up as they mark their rent.|आपकी बिल्डिंग तैयार है। हर परिवार के किराया दर्ज करते ही उसकी खिड़की जल उठती है।|तुमची इमारत तयार आहे. प्रत्येक कुटुंब भाडे नोंदवताच त्याची खिडकी उजळते.
gd_1|Building added|बिल्डिंग जुड़ गई|इमारत जोडली
gd_1h|Done. Your building and its flats are saved.|हो गया। आपकी बिल्डिंग और उसके घर सहेजे गए।|झाले. तुमची इमारत आणि तिची घरे जतन झाली.
gd_2|Add your agreement|अपना करारनामा जोड़ें|आपला करार जोडा
gd_2h|In Sign, choose the PDF or paste its text, then press Read it.|करार टैब में PDF चुनें या टेक्स्ट चिपकाएँ, फिर पढ़ें दबाएँ।|करार टॅबमध्ये PDF निवडा किंवा मजकूर चिकटवा, मग वाचा दाबा.
gd_3|Check every promise|हर वादा जाँचें|प्रत्येक वचन तपासा
gd_3h|For each promise, compare the figure with the quoted words and press This is right, or fix it.|हर वादे की रकम उद्धृत शब्दों से मिलाएँ और यह सही है दबाएँ, या उसे ठीक करें।|प्रत्येक वचनाची रक्कम उद्धृत शब्दांशी जुळवा आणि हे बरोबर आहे दाबा, किंवा दुरुस्त करा.
gd_4|Add the key dates|ज़रूरी तारीख़ें डालें|महत्त्वाच्या तारखा टाका
gd_4h|In Move out, add when the agreement was signed and when families left. Rent is counted from these.|घर छोड़ना टैब में बताएँ कि करारनामा कब हुआ और परिवार कब निकले। किराया इन्हीं से गिना जाता है।|घर सोडणे टॅबमध्ये करार कधी झाला आणि कुटुंबे कधी निघाली ते टाका. भाडे यांवरूनच मोजले जाते.
gd_5|Send each family its link|हर परिवार को उसका लिंक भेजें|प्रत्येक कुटुंबाला त्याची लिंक पाठवा
gd_5h|In File, under Links to share, send each flat its own link on WhatsApp, or copy it.|फ़ाइल टैब में, भेजने वाले लिंक में, हर घर को उसका अपना लिंक WhatsApp पर भेजें या कॉपी करें।|फाइल टॅबमध्ये, पाठवायच्या लिंकमध्ये, प्रत्येक घराला त्याची स्वतःची लिंक WhatsApp वर पाठवा किंवा कॉपी करा.
gd_6|Send the builder its link|बिल्डर को उसका लिंक भेजें|बिल्डरला त्याची लिंक पाठवा
gd_6h|The builder's link lets them say what was paid, with the bank reference. Only families and you can say it came.|बिल्डर के लिंक से वह बताता है कि क्या दिया, बैंक रेफ़रेंस के साथ। मिला यह सिर्फ़ परिवार और आप कह सकते हैं।|बिल्डरच्या लिंकमधून तो काय दिले ते बँक संदर्भासह सांगतो. मिळाले हे फक्त कुटुंबे आणि तुम्ही सांगू शकता.
hw_nav|How to use|कैसे इस्तेमाल करें|कसे वापरावे
w_findph|Society, street or area|सोसाइटी, गली या इलाक़ा|सोसायटी, रस्ता किंवा परिसर
w_typed|Use what you typed|जैसा आपने लिखा, वही रखें|तुम्ही लिहिले तसेच ठेवा
w_typedp|Add the area in the box below|इलाक़ा नीचे के ख़ाने में जोड़ें|परिसर खालच्या रकान्यात जोडा
w_bld|Buildings with this name|इस नाम की बिल्डिंगें|या नावाच्या इमारती
w_areas|Areas that match {a}, so the pin sits close|{a} से मिलते इलाक़े, ताकि पिन पास रहे|{a} शी जुळणारे परिसर, म्हणजे पिन जवळ राहील
w_more|Other places|और जगहें|इतर ठिकाणे
w_noarea|The open map has no place called {a} yet. Pick "Use what you typed": your building is still made, just without a map pin.|खुले नक़्शे पर अभी {a} नाम की कोई जगह नहीं है। "जैसा आपने लिखा, वही रखें" चुनें: आपकी बिल्डिंग फिर भी बनेगी, बस नक़्शे पर पिन नहीं होगा।|खुल्या नकाशावर अजून {a} नावाचे ठिकाण नाही. "तुम्ही लिहिले तसेच ठेवा" निवडा: तुमची इमारत तरीही बनेल, फक्त नकाशावर पिन नसेल.
w_else|Same name, somewhere else|यही नाम, कहीं और|हेच नाव, दुसरीकडे
w_got|Name filled in. Add the area in the box below.|नाम भर गया। इलाक़ा नीचे के ख़ाने में जोड़ें।|नाव भरले. परिसर खालच्या रकान्यात जोडा.
w_gotp|Name and area filled in from what you typed. To put the pin on your building, press Use my location at the building, or add your suburb or city after a comma and pick it from the list.|नाम और इलाक़ा आपके लिखे से भर गए। बिल्डिंग पर पिन लगाने के लिए बिल्डिंग के पास मेरी लोकेशन लें दबाइए, या कॉमा के बाद अपना उपनगर या शहर जोड़कर सूची से चुनिए।|नाव आणि भाग तुम्ही लिहिल्याप्रमाणे भरले. इमारतीवर पिन लावण्यासाठी इमारतीजवळ माझे लोकेशन वापरा दाबा, किंवा स्वल्पविरामानंतर तुमचे उपनगर किंवा शहर जोडून यादीतून निवडा.
w_gota|Your society's name is kept, and the pin starts on that area. Tap your exact building on the map below.|आपकी सोसाइटी का नाम रखा गया, और पिन उस इलाक़े पर है। नीचे नक़्शे पर अपनी असली बिल्डिंग दबाइए।|तुमच्या सोसायटीचे नाव ठेवले, आणि पिन त्या भागावर आहे. खाली नकाशावर तुमची नेमकी इमारत दाबा.
w_gotb|Filled in from the map, with a pin on the building.|नक़्शे से भरा गया, बिल्डिंग पर पिन के साथ।|नकाशावरून भरले, इमारतीवर पिनसह.
w_loc|Use my location|मेरी लोकेशन लें|माझे लोकेशन वापरा
w_locp|Stand at your building, press this, then tap your building on the map.|अपनी बिल्डिंग के पास खड़े होकर इसे दबाइए, फिर नक़्शे पर अपनी बिल्डिंग दबाइए।|तुमच्या इमारतीजवळ उभे राहून हे दाबा, मग नकाशावर तुमची इमारत दाबा.
w_locwait|Finding where you are. Your phone may ask to share your location.|आप कहाँ हैं, यह देखा जा रहा है। फ़ोन लोकेशन देने की इजाज़त माँग सकता है।|तुम्ही कुठे आहात ते पाहत आहे. फोन लोकेशन देण्याची परवानगी मागू शकतो.
w_locok|Map opened where you are. Tap your building on it. Only the spot is used, and nothing about you is saved.|नक़्शा वहीं खुला जहाँ आप हैं। उस पर अपनी बिल्डिंग दबाइए। सिर्फ़ जगह इस्तेमाल होती है, आपके बारे में कुछ सेव नहीं होता।|नकाशा तुम्ही जिथे आहात तिथे उघडला. त्यावर तुमची इमारत दाबा. फक्त जागा वापरली जाते, तुमच्याबद्दल काहीही सेव्ह होत नाही.
w_locno|Location is off or was not allowed. Turn it on in your phone's settings, or type your area instead.|लोकेशन बंद है या इजाज़त नहीं मिली। फ़ोन की सेटिंग में चालू कीजिए, या अपना इलाक़ा लिखिए।|लोकेशन बंद आहे किंवा परवानगी मिळाली नाही. फोनच्या सेटिंगमध्ये चालू करा, किंवा तुमचा भाग लिहा.
o_h|What you get once everything is filled in|सब भरने के बाद आपको क्या मिलता है|सगळे भरल्यावर तुम्हाला काय मिळते
o_p|Each family, the committee and the builder see the same record, each from their own side.|हर परिवार, कमेटी और बिल्डर एक ही रिकॉर्ड देखते हैं, हर कोई अपनी तरफ़ से।|प्रत्येक कुटुंब, कमिटी आणि बिल्डर एकच नोंद पाहतात, प्रत्येकजण आपल्या बाजूने.
o_1|Every promise, with its clause|हर वादा, उसकी धारा के साथ|प्रत्येक वचन, त्याच्या कलमासह
o_1p|Rent, deposit, new flat size, handover date and penalty, each with the agreement's own words beside it.|किराया, डिपॉज़िट, नए फ़्लैट का आकार, सौंपने की तारीख़ और जुर्माना, हर एक के साथ अनुबंध के अपने शब्द।|भाडे, डिपॉझिट, नवीन फ्लॅटचा आकार, ताबा तारीख आणि दंड, प्रत्येकासोबत कराराचे स्वतःचे शब्द.
o_2|How late it is|कितनी देर हो चुकी है|किती उशीर झाला आहे
o_2p|Months past the promised date, and the penalty the agreement gives for that.|वादे की तारीख़ से कितने महीने ऊपर, और उसके लिए अनुबंध का जुर्माना।|वचन दिलेल्या तारखेपासून किती महिने, आणि त्यासाठी कराराचा दंड.
o_3|What is owed, flat by flat|हर फ़्लैट का कितना बाक़ी|प्रत्येक फ्लॅटचे किती बाकी
o_3p|Each month's rent marked came, part or not came by the family, with the total due, and interest where the agreement sets it.|हर महीने का किराया, परिवार ने आया, आधा या नहीं आया लिखा, कुल बाक़ी के साथ, और ब्याज जहाँ अनुबंध में तय हो।|प्रत्येक महिन्याचे भाडे, कुटुंबाने आले, अर्धे किंवा आले नाही असे लिहिलेले, एकूण बाकीसह, आणि व्याज जिथे करारात ठरले असेल.
o_4|A letter to the builder|बिल्डर को पत्र|बिल्डरला पत्र
o_4p|Ready to sign, naming the amounts, the delay and the clauses. You send it yourself.|दस्तख़त के लिए तैयार, रक़म, देरी और धाराओं के साथ। भेजते आप ख़ुद हैं।|सहीसाठी तयार, रक्कम, उशीर आणि कलमांसह. पाठवता तुम्ही स्वतः.
o_5|An evidence file|सबूत की फ़ाइल|पुराव्याची फाइल
o_5p|Every promise, payment and photo with dates, in a file you can print or save as PDF for a meeting, the registrar or a lawyer.|हर वादा, भुगतान और फ़ोटो तारीख़ों के साथ, एक फ़ाइल में जिसे मीटिंग, रजिस्ट्रार या वकील के लिए प्रिंट या PDF कर सकते हैं।|प्रत्येक वचन, पेमेंट आणि फोटो तारखांसह, एका फाइलमध्ये जी मीटिंग, रजिस्ट्रार किंवा वकिलासाठी प्रिंट किंवा PDF करता येते.
o_6|Reminders and links|रिमाइंडर और लिंक|रिमाइंडर आणि लिंक
o_6p|Rent dates in each family's phone calendar, and a private link for each flat and the builder.|हर परिवार के फ़ोन कैलेंडर में किराये की तारीख़ें, और हर फ़्लैट और बिल्डर के लिए अपना लिंक।|प्रत्येक कुटुंबाच्या फोन कॅलेंडरमध्ये भाड्याच्या तारखा, आणि प्रत्येक फ्लॅट व बिल्डरसाठी स्वतःची लिंक.
o_see|See the dues worked out: Maruthi CHS|बाक़ी का हिसाब देखिए: मारुति CHS|बाकीचा हिशोब पाहा: मारुती CHS
o_see2|See an agreement read: Sai Krupa CHS|पढ़ा गया अनुबंध देखिए: साई कृपा CHS|वाचलेला करार पाहा: साई कृपा CHS
ai_h|Where the AI is used|AI कहाँ इस्तेमाल होता है|AI कुठे वापरले जाते
ai_1|Reading the agreement|अनुबंध पढ़ना|करार वाचणे
ai_1p|The AI and Vachan's own rules both read it. A promise is kept only if its exact words are found in the agreement, and a person checks each one.|AI और Vachan के अपने नियम, दोनों उसे पढ़ते हैं। वादा तभी रखा जाता है जब उसके शब्द अनुबंध में मिलें, और हर एक को इंसान जाँचता है।|AI आणि Vachan चे स्वतःचे नियम, दोघे तो वाचतात. वचन तेव्हाच ठेवले जाते जेव्हा त्याचे शब्द करारात सापडतात, आणि प्रत्येक एक माणूस तपासतो.
ai_2|Photos of printed pages|छपे पन्नों की फ़ोटो|छापील पानांचे फोटो
ai_2p|When you add photos instead of a PDF, the AI copies out the text word for word.|PDF की जगह फ़ोटो डालने पर AI पाठ को शब्दशः उतारता है।|PDF ऐवजी फोटो टाकल्यास AI मजकूर शब्दशः उतरवतो.
ai_3|Ask Vachan|Vachan से पूछिए|Vachan ला विचारा
ai_3p|Questions by text or voice, in 8 languages, answered from the 2019 rules and your building's record. AI answers say so.|लिखकर या बोलकर सवाल, 8 भाषाओं में, 2019 के नियमों और आपकी बिल्डिंग के रिकॉर्ड से जवाब। AI के जवाब पर यह लिखा होता है।|लिहून किंवा बोलून प्रश्न, 8 भाषांमध्ये, 2019 च्या नियमांतून आणि तुमच्या इमारतीच्या नोंदीतून उत्तरे. AI च्या उत्तरावर तसे लिहिलेले असते.
ai_no|Dates, delays, money owed and votes are worked out by fixed rules, never by the AI.|तारीख़ें, देरी, बाक़ी पैसे और वोट तय नियमों से गिने जाते हैं, AI से कभी नहीं।|तारखा, उशीर, बाकी पैसे आणि मते ठरलेल्या नियमांनी मोजली जातात, AI ने कधीच नाही.
w_gfrom|From Google Maps|Google Maps से|Google Maps वरून
w_gnone|Google Maps has nothing by that name. Pick the first row to keep what you typed, or use your location.|Google Maps पर इस नाम से कुछ नहीं मिला। लिखा हुआ रखने के लिए पहली पंक्ति चुनिए, या अपनी लोकेशन लीजिए।|Google Maps वर या नावाने काही सापडले नाही. लिहिलेले ठेवण्यासाठी पहिली ओळ निवडा, किंवा तुमचे लोकेशन वापरा.
w_ggot|Filled in from Google Maps. It has no floors or flat count, so add those below.|Google Maps से भरा गया। उसमें मंज़िलें या फ़्लैटों की गिनती नहीं होती, वे नीचे भरिए।|Google Maps वरून भरले. त्यात मजले किंवा फ्लॅटची संख्या नसते, ती खाली भरा.
w_gpinh|Is this your building? Tap it on the map to be sure|क्या यही आपकी बिल्डिंग है? पक्का करने के लिए नक़्शे पर दबाइए|हीच तुमची इमारत आहे का? खात्रीसाठी नकाशावर दाबा
w_gtap|Address filled in from where you tapped. Google Maps has no name for that building, so your typed name stays.|आपने जहाँ दबाया, वहाँ का पता भर गया। Google Maps पर उस बिल्डिंग का नाम नहीं है, इसलिए आपका लिखा नाम रहेगा।|तुम्ही जिथे दाबले तिथला पत्ता भरला. Google Maps वर त्या इमारतीचे नाव नाही, म्हणून तुमचे लिहिलेले नाव राहील.
w_gtapn|Filled in from the place you tapped on Google Maps.|Google Maps पर दबाई जगह से भरा गया।|Google Maps वर दाबलेल्या जागेवरून भरले.
gm_h|What Google Maps has on it|Google Maps पर इसकी जानकारी|Google Maps वर याची माहिती
gm_name|Name|नाम|नाव
gm_addr|Full address|पूरा पता|पूर्ण पत्ता
gm_area|Area|इलाक़ा|भाग
gm_pin|PIN code|पिन कोड|पिन कोड
gm_kind|Kind of place|जगह का प्रकार|ठिकाणाचा प्रकार
gm_spot|Map point|नक़्शे पर जगह|नकाशावरील जागा
gm_open|Open in Google Maps|Google Maps में खोलें|Google Maps मध्ये उघडा
gm_none|Google Maps doesn't have floors, the number of flats, the builder or the year built. Fill those in below.|Google Maps में मंज़िलें, फ़्लैटों की गिनती, बिल्डर या बनने का साल नहीं होता। ये नीचे भरिए।|Google Maps मध्ये मजले, फ्लॅटची संख्या, बिल्डर किंवा बांधणीचे वर्ष नसते. हे खाली भरा.
gm_load|Getting the details from Google Maps…|Google Maps से जानकारी ला रहे हैं…|Google Maps वरून माहिती आणत आहे…
gm_fail|Google Maps didn't answer. Fill in the boxes below, or try again.|Google Maps ने जवाब नहीं दिया। नीचे के ख़ाने भरिए, या फिर कोशिश कीजिए।|Google Maps ने उत्तर दिले नाही. खालचे रकाने भरा, किंवा पुन्हा प्रयत्न करा.
om_h|What the open maps know about it|खुले नक़्शे इसके बारे में क्या जानते हैं|खुले नकाशे याबद्दल काय जाणतात
om_none|From OpenStreetMap, free and open. It rarely has floors, flat counts, the builder or the year built, so fill those in below. A society's name shows only where someone has mapped it.|OpenStreetMap से, मुफ़्त और खुला। इसमें मंज़िलें, फ़्लैटों की गिनती, बिल्डर या बनने का साल कम ही होते हैं, वे नीचे भरिए। सोसाइटी का नाम वहीं दिखता है जहाँ किसी ने उसे नक़्शे पर डाला हो।|OpenStreetMap कडून, मोफत आणि खुले. त्यात मजले, फ्लॅटची संख्या, बिल्डर किंवा बांधणीचे वर्ष क्वचितच असते, ते खाली भरा. सोसायटीचे नाव तिथेच दिसते जिथे कोणी ते नकाशावर टाकले असेल.
w_pinh|Now tap your exact building|अब अपनी असली बिल्डिंग दबाइए|आता तुमची नेमकी इमारत दाबा
w_pinbtn|Tap your exact building on the map|नक़्शे पर अपनी असली बिल्डिंग दबाइए|नकाशावर तुमची नेमकी इमारत दाबा
w_pinok|Pin moved onto the building you tapped. Your society's name stays as typed.|पिन आपकी दबाई बिल्डिंग पर आ गया। सोसाइटी का नाम वैसा ही रहा।|पिन तुम्ही दाबलेल्या इमारतीवर आला. सोसायटीचे नाव तसेच राहिले.
w_pinhere|Pin put on the spot you tapped. Your society's name stays as typed.|पिन आपकी दबाई जगह पर लग गया। सोसाइटी का नाम वैसा ही रहा।|पिन तुम्ही दाबलेल्या जागी लागला. सोसायटीचे नाव तसेच राहिले.
`;
export const W = {}; for (const l of R.trim().split('\n')) { const [k, ...v] = l.split('|'); if (W[k] || v.length !== 3) throw Error('words: ' + k); W[k] = v; }
// English, Hindi and Marathi sit in the tables. Every other language is one file in lang/, a key to its words, read only when it is chosen.
export const LANGS = [['en', 'English'], ['hi', 'हिन्दी'], ['mr', 'मराठी'], ['gu', 'ગુજરાતી'], ['bn', 'বাংলা'], ['ta', 'தமிழ்'], ['te', 'తెలుగు'], ['kn', 'ಕನ್ನಡ']];
export const SPEECH = { en: 'en-IN', hi: 'hi-IN', mr: 'mr-IN', gu: 'gu-IN', bn: 'bn-IN', ta: 'ta-IN', te: 'te-IN', kn: 'kn-IN' };
const get = () => { try { return localStorage.getItem('vachan-lang'); } catch { return null; } };
export let lang = LANGS.some(l => l[0] === get()) ? get() : 'en';
let XL = {};
const more = async l => { XL = {}; if (LANGS.findIndex(x => x[0] === l) > 2) try { XL = (await import(`./lang/${l}.js`)).default; } catch { XL = {}; } };
await more(lang);
export const setLang = async l => { lang = l; try { localStorage.setItem('vachan-lang', l); } catch { /* private window */ } document.documentElement.lang = l; await more(l); };
/** One phrase in the chosen language: a [English, Hindi, Marathi] row, or for other languages that language's file, else English. */
export const li = (row, k) => { const i = LANGS.findIndex(l => l[0] === lang); return (i < 3 ? row?.[i] : XL[k]) ?? row?.[0] ?? k; };
export const st = (en, row) => { const i = LANGS.findIndex(l => l[0] === lang); return i === 0 ? en : i < 3 ? (row?.[i - 1] ?? en) : (XL['st:' + en] ?? en); };
export const inEn = f => { const w = lang; lang = 'en'; try { return f(); } finally { lang = w; } };
export const t = (k, o = {}) => li(W[k], k).replace(/\{(\w+)\}/g, (_, x) => o[x] ?? '');
export const inr = n => '₹' + Math.round(n).toLocaleString('en-IN');
export const dt = (s, o) => s ? new Date(s + 'T00:00').toLocaleDateString(SPEECH[lang] || 'en-IN', { day: 'numeric', month: 'short', year: 'numeric', numberingSystem: 'latn', ...o }) : '';
export const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
/** A promise in words: ₹12,000 a month, then +10% every 12 months */
export function worth(k, v) {
  const n = x => (+x).toLocaleString('en-IN'); if (!v) return '';
  if (k === 'months') return `${n(v.amt)} ${t('u_m')} ${t(v.from === 'cc' ? 'from_cc' : 'from_ho')}`; if (k === 'grace') return `${n(v.amt)} ${t('u_m')}`; if (k === 'defect') return `${n(v.amt)} ${t(v.amt === 1 ? 'u_y1' : 'u_y')}`; if (k === 'interest') return `${n(v.amt)}% ${t('u_yr')}`; if (k === 'parking') return n(v.amt);
  if (k === 'up') return t('upv', { p: v.up.join('%, +'), n: v.every || 12 }); if (k === 'area') return v.unit === 'pct' ? `${n(v.amt)}% ${t('u_more')}` : `${n(v.amt)} ${t('u_sf')}`; if (k === 'penalty') return `${inr(v.amt)} ${t('u_mon')}`; if (k === 'short') return `${inr(v.amt)} ${t('u_sqft')}`; if (v.unit === 'months') return `${n(v.amt)} ${t('u_rent')}`;
  const one = v.kinds ? Object.entries(v.kinds).map(([a, b]) => `${a}: ${inr(b)}`).join(', ') : (v.amt % 1 ? '₹' + v.amt : inr(v.amt)); return one + (v.unit === 'sqft' ? ' ' + t('u_sqft') : v.unit === 'society' ? ' ' + t('u_soc') : '') + (k === 'rent' ? ' ' + t('u_mon') + (v.up?.length ? ', ' + worth('up', v) : '') : '');
}
