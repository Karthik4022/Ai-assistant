export const officialSources = [
 {title:'TNPSC Group IV Tamil Eligibility-cum-Scoring Test — Code 496',url:'https://tnpsc.gov.in/static_pdf/syllabus/496_Group%20IV%20Syllabus.pdf',topic:'Group 4, seven Tamil units',status:'Official TNPSC syllabus, consulted 26 Dec 2026'},
 {title:'TNPSC Group IV Notification 11/2026',url:'https://www.tnpsc.gov.in/document/tamil/group4_tamil.pdf',topic:'2026 recruitment notification and examination date',status:'Official TNPSC notification, heading consulted 26 Dec 2026'},
 {title:'TNPSC Group II/IIA Notification 07/2026',url:'https://www.tnpsc.gov.in/Document/english/07_2026%20Dated_11.08.2026%20English%20version.pdf',topic:'Preliminary General Tamil and Main Paper I Tamil eligibility',status:'Official TNPSC notification Annexure III, consulted 26 Dec 2026'},
 {title:'TNPSC Group II/IIA 2025 Notification Annexure III — Code 495',url:'https://tnpsc.gov.in/Document/english/GRP2_11_2025_ENGLISH.pdf',topic:'Group 2/2A preliminary General Tamil',status:'Official TNPSC notification, consulted 26 Dec 2026'},
 {title:'TNPSC Group IV revised exam scheme',url:'https://tnpsc.gov.in/static_pdf/syllabus/G4_Scheme_Revised_27012022.pdf',topic:'200 question paper and Tamil Part A marks',status:'Official TNPSC scheme, consulted 26 Dec 2026'},
 {title:'TNPSC previous question papers',url:'https://tnpsc.gov.in/Tamil/previous-questions.html',topic:'Previous-year papers',status:'Official index only; no questions transcribed'},
 {title:'TNPSC answer key index',url:'https://www.tnpsc.gov.in/english/answerkeys.aspx',topic:'Answer keys',status:'Official index only; no answer claims imported'}
];
export const kuralChapters=['ஒழுக்கமுடைமை','பொறையுடைமை','ஊக்கமுடைமை','விருந்தோம்பல்','அறன் வலியுறுத்தல்','ஈகை','பெரியாரைத் துணைக்கோடல்','வினை செயல்வகை','அவையஞ்சாமை','கண்ணோட்டம்','அன்புடைமை','கல்வி','நடுநிலைமை','கூடா ஒழுக்கம்','கல்லாமை','செங்கோன்மை','பண்புடைமை','நட்பாராய்தல்','புறங்கூறாமை','அருளுடைமை'];
export const additionalScholars=['டி.கே. சிதம்பரநாதர்','குன்றக்குடி அடிகளார்','காயிதே மில்லத்','தாரா பாரதி','முடியரசன்','தமிழ் ஒளி','உருத்திரங்கண்ணனார்','கி.வா. ஜகந்நாதன்'];
const units = [
 {id:'grammar',name:'இலக்கணம்',en:'Grammar',count:25,icon:'அ',color:'violet',topics:[
 'பிரித்து எழுதுதல்','சேர்த்து எழுதுதல்','சந்திப்பிழை','குறில், நெடில் வேறுபாடு','லகர, ளகர, ழகர வேறுபாடு','னகர, ணகர வேறுபாடு','ரகர, றகர வேறுபாடு','இனவெழுத்துகள்','சுட்டு எழுத்துகள்','வினா எழுத்துகள்','ஒருமை பன்மை','வேர்ச்சொல்','வினைமுற்று','வினையெச்சம்','வினையாலணையும் பெயர்','பெயரெச்சம்','அயற்சொல் – தமிழ்ச்சொல்','எதிர்ச்சொல்','வினைச்சொல்','எழுத்துப் பிழை மற்றும் ஒற்றுப்பிழை','இரு வினைச்சொற்களின் வேறுபாடு']},
 {id:'vocabulary',name:'சொல்லகராதி',en:'Vocabulary',count:15,icon:'சொ',color:'peach',topics:[
 'எதிர்ச்சொல்','ஓரெழுத்து ஒரு மொழி','ஒருபொருள் தரும் சொற்கள்','பொருந்தாச் சொல்','அகர வரிசை','ஒருபொருள் பன்மொழி','இருபொருள் குறிக்கும் சொற்கள்','பேச்சு வழக்கு – எழுத்து வழக்கு','சொல்லும் பொருளும்','இணையான சொல்','கோடிட்ட இடத்தில் சரியான சொல்','ஊர்ப் பெயர்களின் மரூஉ','ஒரு – ஓர் பிழைத் திருத்தம்','சொற்களை இணைத்தல்','இணைப்புச் சொற்கள்']},
 {id:'writing',name:'எழுதும் திறன்',en:'Writing skills',count:15,icon:'எ',color:'mint',topics:[
 'சொற்றொடர் அமைத்தல்','தொடர் வகைகள்','செய்வினை – செயப்பாட்டு வினை','தன்வினை – பிறவினை','ஒருமைப் பன்மைத் தொடர்','திணை மரபு','பால் மரபு','காலப் பொருத்தம்','இளமைப் பெயர்','ஒலி மரபு','வினை மரபு','தொகை மரபு','நிறுத்தற்குறிகள்']},
 {id:'terms',name:'கலைச் சொற்கள்',en:'Technical terms',count:10,icon:'க',color:'blue',topics:[
 'அறிவியல் கலைச்சொற்கள்','கல்வி கலைச்சொற்கள்','மருத்துவக் கலைச்சொற்கள்','மேலாண்மை மற்றும் சட்டம்','புவியியல் சொற்கள்','தொழில்நுட்பச் சொற்கள்','ஊடகம் மற்றும் தகவல் தொழில்நுட்பம்']},
 {id:'reading',name:'வாசித்துப் புரிதல்',en:'Reading comprehension',count:15,icon:'வா',color:'yellow',topics:[
 'பத்தியை வாசித்தல்','செய்தி மற்றும் தலையங்கம்','அரசுச் செய்தி மற்றும் கட்டுரை','உவமைத் தொடர்','மரபுத் தொடர்','பழமொழியின் பொருள்','ஆவண உள்ளடக்கப் புரிதல்']},
 {id:'translation',name:'எளிய மொழிபெயர்ப்பு',en:'Translation',count:5,icon:'மொ',color:'rose',topics:[
 'ஆங்கிலச் சொல்லுக்குத் தமிழ்ச் சொல்','பிறமொழிச் சொல்லுக்குத் தமிழ்ச் சொல்','கணினி சாதனச் சொற்கள்','ஆவணத் தலைப்பு மற்றும் கோப்புகள்','கடிதம், மனு மொழிபெயர்ப்பு']},
 {id:'literature',name:'இலக்கியம் & தமிழறிஞர்',en:'Literature & scholars',count:15,icon:'இ',color:'lavender',topics:[
 'திருக்குறள் – 20 அதிகாரங்கள்','நாலடியார்','நான்மணிக்கடிகை','பழமொழி நானூறு','முதுமொழிக்காஞ்சி','திரிகடுகம்','இன்னா நாற்பது','சிறுபஞ்சமூலம்','ஏலாதி','அவ்வையார் பாடல்கள்','தமிழின் தொன்மை மற்றும் திராவிட மொழிகள்','உ.வே. சாமிநாத ஐயர்','தெ.பொ. மீனாட்சிசுந்தரனார்','சி. இலக்குவனார்','தேவநேயப் பாவாணர்','பாவலரேறு பெருஞ்சித்திரனார்','ஜி.யு. போப்','வீரமாமுனிவர்','பாவேந்தர் பாரதிதாசன்','கண்ணதாசன்','வேலுநாச்சியார்','பட்டுக்கோட்டை கல்யாணசுந்தரம்','நாமக்கல் கவிஞர்','மற்ற தமிழ்ச் சான்றோர்கள்',...kuralChapters.map(name=>`திருக்குறள்: ${name}`),...additionalScholars]}
];
export const group4 = units;
export const group2 = units.map(u=>({...u,topics:[...u.topics]}));
export const getUnit=id=>units.find(u=>u.id===id);
export const topicId=(unit,index)=>`${unit}-${index}`;
export const allTopics=units.flatMap(u=>u.topics.map((name,index)=>({id:topicId(u.id,index),name,unit:u.id,unitName:u.name,index})));
