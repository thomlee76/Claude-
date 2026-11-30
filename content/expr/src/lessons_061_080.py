# -*- coding: utf-8 -*-
from _helpers import E, D, N, BUILD, PICK
L = {}

L[61] = {
 "key": ["Don't tell me"],
 "meaning": N("Так реагируют, когда по ситуации догадываются о неприятной новости и очень надеются ошибиться: «Только не говори, что…», «Неужели…?». После Don't tell me идёт обычное утвердительное предложение: Don't tell me you lost the key. Это не буквальная просьба молчать, а эмоция — наполовину тревога, наполовину досада.",
              "상황을 보고 안 좋은 쪽으로 짐작이 갈 때, '제발 아니길' 하는 마음으로 던지는 말이에요. Don't tell me 뒤에는 주어와 동사가 있는 평범한 문장이 그대로 와요. 정말로 '말하지 마'라는 명령이 아니라, 반쯤 걱정하고 반쯤 어이없어하는 반응이라는 점이 중요해요."),
 "work": [
  E("Don't tell me the distributor wants another discount.","Только не говори, что дистрибьютор опять хочет скидку.","설마 대리점이 또 할인해 달라는 건 아니죠?"),
  E("Don't tell me the shipment is stuck at customs again.","Только не говори, что груз опять застрял на таможне.","설마 화물이 또 세관에 묶인 건 아니죠?"),
  E("Don't tell me the registration certificate expired.","Только не говори, что регистрационное удостоверение истекло.","설마 등록증이 만료된 건 아니죠?"),
  E("Don't tell me the hospital in Tashkent still hasn't paid.","Неужели больница в Ташкенте до сих пор не заплатила?","설마 타슈켄트 병원이 아직도 대금을 안 낸 건 아니죠?"),
 ],
 "life": [
  E("Don't tell me you forgot your passport.","Только не говори, что ты забыл паспорт.","설마 여권 두고 온 건 아니지?"),
  E("Don't tell me it's raining again.","Только не говори, что опять дождь.","설마 또 비 오는 건 아니지?"),
  E("Don't tell me you ate the whole cake.","Неужели ты съел весь торт?","설마 케이크 혼자 다 먹은 건 아니지?"),
  E("Don't tell me the gym is closed today.","Только не говори, что спортзал сегодня закрыт.","설마 오늘 헬스장 문 닫은 건 아니겠지?"),
 ],
 "dialogue": [
  D("A","I have some bad news about the demo unit.","У меня плохие новости насчёт демо-аппарата.","데모 장비 관련해서 안 좋은 소식이 있어요."),
  D("B","Don't tell me it got damaged in shipping.","Только не говори, что его повредили при перевозке.","설마 배송 중에 파손된 건 아니죠?"),
  D("A","No, it's fine. But it's still at the airport.","Нет, он цел. Но он всё ещё в аэропорту.","아니요, 장비는 괜찮아요. 그런데 아직 공항에 있어요."),
  D("B","Don't tell me it won't arrive before the meeting.","Только не говори, что он не успеет к встрече.","설마 미팅 전까지 못 오는 건 아니죠?", True),
 ],
 "notes": [
  N("I hope you didn't… — спокойнее и вежливее. Don't tell me звучит эмоциональнее, с оттенком «ну нет, только не это».",
    "I hope you didn't...는 더 차분하고 정중한 표현이에요. Don't tell me는 '아, 설마...' 하는 감정이 훨씬 강하게 들어가요."),
  N("После Don't tell me не нужен вопросительный порядок слов: Don't tell me you forgot ✓, Don't tell me did you forget ✗. Вопросительная интонация при этом допустима.",
    "Don't tell me 뒤에는 의문문 어순을 쓰지 않아요. Don't tell me you forgot이 맞고 Don't tell me did you forget은 틀려요. 끝을 올려 말하는 건 괜찮아요."),
  N("Можно сказать коротко: Don't tell me! — «Только не это!», когда собеседник только начал рассказывать, а вы уже догадались.",
    "상대가 말을 꺼내자마자 짧게 Don't tell me!라고만 해도 '설마!', '아니겠지!'라는 반응이 돼요."),
 ],
 "quiz": [
  BUILD("Только не говори, что рейс отменили.","설마 비행기 취소된 건 아니겠지?","Don't tell me the flight got canceled.",["did","says","to"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "Don't tell me you missed the train.","Don't tell me did you miss the train?",
       "После Don't tell me идёт обычное утвердительное предложение, без инверсии.",
       "Don't tell me 뒤에는 평서문 어순이 와요."),
 ],
}

L[62] = {
 "key": ["can't be"],
 "meaning": N("can't be здесь не про способность, а про уверенный вывод: «не может быть», «быть такого не может». Говорящий смотрит на факты и почти уверен, что это неправда. О прошлом говорят can't have been: That can't have been easy. Частая ошибка — mustn't be в этом значении: отрицательный вывод в английском выражается через can't.",
              "can't be는 '~할 수 없다'는 능력이 아니라 '~일 리가 없어'라는 강한 추측이에요. 근거를 보고 '말도 안 돼, 그럴 리 없어'라고 확신할 때 써요. 과거 일은 can't have been으로 말하고, 이 의미로 mustn't be를 쓰면 틀린다는 점에 주의하세요."),
 "work": [
  E("Their tender price can't be that low. There must be a catch.","Их цена на тендере не может быть такой низкой. Тут какой-то подвох.","그쪽 입찰가가 그렇게 낮을 리가 없어요. 뭔가 있어요."),
  E("The shipment can't be in Tashkent already. It left on Monday.","Груз не может быть уже в Ташкенте. Он вышел только в понедельник.","화물이 벌써 타슈켄트에 도착했을 리가 없어요. 월요일에 출발했는데요."),
  E("That can't be our invoice. The amount is way off.","Это не может быть наш инвойс. Сумма совсем не та.","그게 우리 인보이스일 리가 없어요. 금액이 완전히 달라요."),
  E("The detector can't be broken. We installed it last week.","Детектор не может быть сломан. Мы его поставили на прошлой неделе.","디텍터가 고장 났을 리가 없어요. 지난주에 설치했는데요."),
 ],
 "life": [
  E("It can't be five o'clock already.","Не может быть, что уже пять.","벌써 다섯 시일 리가 없어."),
  E("This milk can't be bad. I just bought it.","Молоко не может быть прокисшим. Я его только что купил.","이 우유가 상했을 리가 없어. 방금 샀는데."),
  E("Your son can't be in college already!","Не может быть, что твой сын уже студент!","아드님이 벌써 대학생일 리가 없어요!"),
  E("You can't be hungry again. We just had lunch.","Не может быть, что ты опять голодный. Мы же только пообедали.","또 배고플 리가 없잖아. 방금 점심 먹었는데."),
 ],
 "dialogue": [
  D("A","Our hotel costs four hundred dollars a night.","Наш отель стоит четыреста долларов за ночь.","우리 호텔이 1박에 400달러래요."),
  D("B","That can't be right. I booked it for half that.","Не может быть. Я бронировал вдвое дешевле.","그럴 리가 없어요. 제가 그 절반 가격에 예약했는데요."),
  D("A","Look, it's right here on the confirmation.","Смотри, вот же, в подтверждении.","보세요, 예약 확인서에 그렇게 나와 있어요."),
  D("B","That can't be our booking. Let me call the front desk.","Это не может быть наша бронь. Сейчас позвоню на ресепшен.","그게 우리 예약일 리가 없어요. 프런트에 전화해 볼게요.", True),
 ],
 "notes": [
  N("Пара для выводов: must be — «наверняка так», can't be — «наверняка не так». He must be tired / He can't be tired.",
    "must be는 '틀림없이 ~야', can't be는 '~일 리가 없어'로 서로 짝을 이뤄요."),
  N("couldn't be звучит чуть мягче: It couldn't be him. Вопрос Can it be true? — книжный; в разговоре скажут Is that really true?",
    "couldn't be는 조금 더 부드러운 느낌이에요. Can it be true?는 문어적이라 대화에서는 Is that really true?를 더 많이 써요."),
  N("You can't be serious! — готовая фраза-реакция: «Ты шутишь?!». Подходит, когда новость звучит абсурдно.",
    "You can't be serious!는 '농담이죠?' 하고 놀랄 때 쓰는 굳어진 표현이에요."),
 ],
 "quiz": [
  BUILD("Это не может быть мой чемодан.","이게 제 가방일 리가 없어요.","This can't be my suitcase.",["mustn't","is","not"]),
  PICK("«Не может быть, что он дома — он в Дубае». Как сказать?","'그 사람이 집에 있을 리 없어요. 두바이에 있거든요.'는?",
       "He can't be home. He's in Dubai.","He mustn't be home. He's in Dubai.",
       "Отрицательный логический вывод — can't be. Mustn't выражает запрет.",
       "'~일 리가 없다'는 can't be로 말해요. mustn't는 금지의 의미예요."),
 ],
}

L[63] = {
 "key": ["Why is it so", "Why was it so"],
 "meaning": N("«Почему так…?» — удивляемся или жалуемся, что чего-то слишком много: жарко, дорого, сложно. It здесь «пустое» и обозначает погоду, место или ситуацию в целом. После so идёт прилагательное, а дальше можно добавить to + глагол: Why is it so hard to get a taxi?",
              "어떤 상황이 유난히 덥거나, 비싸거나, 어려울 때 '왜 이렇게 ~하지?' 하고 의아해하거나 투덜대는 표현이에요. 여기서 it은 날씨, 장소, 상황을 막연히 가리키는 주어예요. so 뒤에 형용사를 쓰고, to+동사를 붙이면 '~하는 게 왜 이렇게 ...하지?'로 넓힐 수 있어요."),
 "work": [
  E("Why is it so hard to get a straight answer from customs?","Почему так сложно добиться от таможни внятного ответа?","세관한테서 확실한 답 하나 듣기가 왜 이렇게 힘들까요?"),
  E("Why is it so hard to register equipment in Brazil?","Почему в Бразилии так сложно зарегистрировать оборудование?","브라질은 장비 등록하기가 왜 이렇게 어렵죠?"),
  E("Why is it so quiet at our booth today?","Почему сегодня у нашего стенда так пусто?","오늘 우리 부스가 왜 이렇게 한산하죠?"),
  E("Why was it so expensive to ship to Lima this time?","Почему в этот раз доставка в Лиму вышла такой дорогой?","이번엔 리마까지 운송비가 왜 그렇게 비쌌죠?"),
 ],
 "life": [
  E("Why is it so hot in here?","Почему здесь так жарко?","여기 왜 이렇게 덥지?"),
  E("Why is it so hard to wake up on Mondays?","Почему по понедельникам так тяжело просыпаться?","월요일엔 일어나기가 왜 이렇게 힘들지?"),
  E("Why was it so busy at the gym yesterday?","Почему вчера в спортзале было столько народу?","어제 헬스장에 왜 그렇게 사람이 많았지?"),
  E("Why is it so hard to get the kids to bed?","Почему так сложно уложить детей спать?","애들 재우기가 왜 이렇게 힘들지?"),
 ],
 "dialogue": [
  D("A","Why is it so humid today?","Почему сегодня так влажно?","오늘 왜 이렇게 습하지?"),
  D("B","It's the rainy season. It'll be like this all week.","Сезон дождей. Всю неделю так будет.","장마철이라 그래요. 일주일 내내 이럴 거예요."),
  D("A","Ugh. And the traffic is terrible too.","Ох. И пробки ужасные.","아, 차도 엄청 막히네요."),
  D("B","I know. Why is it so hard to get anywhere on time here?","Да уж. Почему здесь так сложно куда-то успеть вовремя?","그러게요. 여기선 왜 이렇게 어딜 제시간에 가기가 힘들까요?", True),
 ],
 "notes": [
  N("Why is it so…? — о ситуации в целом. О конкретном предмете или человеке it заменяют: Why is this coffee so bitter? / Why are you so tired?",
    "상황 전체가 아니라 특정 대상을 말할 때는 it 대신 그 대상을 주어로 써요. Why is this coffee so bitter? / Why are you so tired?"),
  N("Не путайте so и such: so + прилагательное (so expensive), such + существительное (such an expensive hotel).",
    "so 뒤에는 형용사, such 뒤에는 명사구가 와요. so expensive / such an expensive hotel."),
  N("Тон зависит от интонации: искреннее любопытство или жалоба. При клиентах лучше мягче: I wonder why it's so busy today.",
    "억양에 따라 순수한 궁금증이 되기도, 불평이 되기도 해요. 고객 앞에서는 I wonder why it's so busy today처럼 부드럽게 말하는 게 좋아요."),
 ],
 "quiz": [
  BUILD("Почему здесь так шумно?","여기 왜 이렇게 시끄럽지?","Why is it so noisy here?",["such","does","very"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "Why is it so cold in here?","Why is it such cold in here?",
       "Перед прилагательным без существительного нужно so, а не such.",
       "명사 없이 형용사만 올 때는 such가 아니라 so를 써요."),
 ],
}

L[64] = {
 "key": ["tired of"],
 "meaning": N("I'm tired of + существительное или -ing — «мне надоело», «я устал от…». Речь не о физической усталости, а о раздражении от того, что тянется или повторяется слишком долго. Не путайте с tired from: I'm tired from the flight — «я устал после перелёта» (физически).",
              "I'm tired of 뒤에 명사나 -ing를 붙여 '~가 지겨워, ~하는 데 질렸어'라고 말해요. 몸이 피곤하다는 게 아니라 같은 일이 계속 반복돼서 짜증 나고 지쳤다는 감정이에요. tired from은 '~ 때문에 몸이 피곤하다'는 뜻이라 구별해야 해요."),
 "work": [
  E("I'm tired of chasing the same distributor for payment.","Мне надоело выбивать оплату из одного и того же дистрибьютора.","같은 대리점한테 대금 독촉하는 것도 이제 지겨워요."),
  E("Our dealers are tired of waiting for spare parts.","Дилерам надоело ждать запчасти.","대리점들이 부품 기다리는 데 지쳤어요."),
  E("I'm tired of video calls at midnight.","Мне надоели созвоны в полночь.","한밤중에 화상회의 하는 것도 지겨워요."),
  E("I'm getting tired of revising this quotation.","Мне уже начинает надоедать переделывать это КП.","이 견적서 고치는 것도 슬슬 지겨워지네요."),
 ],
 "life": [
  E("I'm tired of this weather.","Как же надоела эта погода.","이 날씨 정말 지겹다."),
  E("I'm tired of eating out every night. Let's cook at home.","Надоело каждый вечер есть в ресторанах. Давай готовить дома.","매일 저녁 외식하는 것도 지겨워. 집에서 해 먹자."),
  E("The kids are tired of the same cartoons.","Детям надоели одни и те же мультики.","애들이 맨날 똑같은 만화 보는 걸 지겨워해요."),
  E("I'm tired of paying so much for gas.","Надоело столько платить за бензин.","기름값 이렇게 많이 내는 거 지겨워요."),
 ],
 "dialogue": [
  D("A","Want to get burgers again tonight?","Опять бургеры сегодня вечером?","오늘 저녁에도 버거 먹을래요?"),
  D("B","Honestly, I'm tired of fast food.","Честно, мне надоел фастфуд.","솔직히 패스트푸드 지겨워요."),
  D("A","Fair enough. Korean food, then?","Справедливо. Тогда корейская кухня?","그럴 만하죠. 그럼 한식 어때요?"),
  D("B","Perfect. I'm tired of eating the same thing every day.","Отлично. Мне надоело есть одно и то же каждый день.","좋아요. 매일 똑같은 거 먹는 거 지겨웠어요.", True),
 ],
 "notes": [
  N("tired of — надоело (эмоция), tired from — устал от (физически): I'm tired from the gym. Сравните: I'm tired of the gym — «мне надоел спортзал».",
    "tired of는 지겨움(감정), tired from은 몸의 피로예요. I'm tired from the gym은 '운동해서 피곤해', I'm tired of the gym은 '헬스장 지겨워'예요."),
  N("Усиление: I'm sick of… / I'm sick and tired of… — ещё эмоциональнее. В деловом общении лучше не злоупотреблять.",
    "I'm sick of..., I'm sick and tired of...는 감정이 더 강해요. 업무 자리에서는 너무 자주 쓰지 않는 게 좋아요."),
  N("После of — только существительное или -ing: I'm tired of waiting ✓, I'm tired of wait ✗. «Начинает надоедать» — I'm getting tired of…",
    "of 뒤에는 명사나 -ing만 와요. I'm tired of wait는 틀려요. '슬슬 지겨워진다'는 I'm getting tired of...로 말해요."),
 ],
 "quiz": [
  BUILD("Мне надоело стоять в пробках.","차 막히는 데 갇혀 있는 거 지겨워요.","I'm tired of sitting in traffic.",["from","sit","to"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "I'm tired of waiting for his reply.","I'm tired of wait for his reply.",
       "После предлога of глагол ставится в форме -ing.",
       "전치사 of 뒤에는 동사를 -ing 형태로 써요."),
 ],
}

L[65] = {
 "key": ["Didn't you say", "Didn't she say", "Didn't they say"],
 "meaning": N("«Ты же говорил, что…?» — напоминаем человеку его же слова, потому что сейчас что-то не сходится. Отрицательный вопрос здесь передаёт удивление или лёгкий упрёк, а не сомнение. После say обычно идёт придаточное в прошедшем времени: Didn't you say you were busy?",
              "예전에 상대가 한 말과 지금 상황이 안 맞을 때 '~한다고 하지 않았어?' 하고 확인하는 표현이에요. 부정 의문문이라 놀람이나 살짝 따지는 느낌이 들어가요. say 뒤 내용은 보통 과거형으로 시제를 맞춰요(you were, you'd)."),
 "work": [
  E("Didn't you say the shipment left last week?","Ты же говорил, что груз ушёл на прошлой неделе?","화물 지난주에 나갔다고 하지 않았어요?"),
  E("Didn't they say they'd pay by the end of the month?","Они же говорили, что заплатят до конца месяца?","그쪽에서 월말까지 입금한다고 하지 않았어요?"),
  E("Didn't you say the certificate was ready?","Вы же говорили, что удостоверение готово?","등록증 나왔다고 하지 않았어요?"),
  E("Didn't she say the hospital wanted training on Monday?","Она же говорила, что больница хочет обучение в понедельник?","그분이 병원에서 월요일에 교육을 원한다고 하지 않았어요?"),
 ],
 "life": [
  E("Didn't you say you were on a diet?","Ты же говорил, что сидишь на диете?","너 다이어트 중이라고 하지 않았어?"),
  E("Didn't you say Grandma was coming tomorrow?","Ты же говорила, что бабушка приезжает завтра?","할머니 내일 오신다고 하지 않았어?"),
  E("Didn't she say the party started at seven?","Она же говорила, что вечеринка в семь?","걔가 파티 일곱 시에 시작한다고 하지 않았어?"),
  E("Didn't you say you'd already booked the hotel in Osaka?","Ты же говорил, что уже забронировал отель в Осаке?","오사카 호텔 벌써 예약했다고 하지 않았어?"),
 ],
 "dialogue": [
  D("A","I'm heading home. See you tomorrow.","Я домой. До завтра.","저 먼저 들어갈게요. 내일 봐요."),
  D("B","Wait, didn't you say you'd help me with the report?","Подожди, ты же говорил, что поможешь мне с отчётом?","잠깐만요, 보고서 도와준다고 하지 않았어요?"),
  D("A","Oh no, I totally forgot. Can we do it tomorrow morning?","Ой, совсем забыл. Давай завтра утром?","아, 완전히 깜빡했어요. 내일 아침에 해도 될까요?"),
  D("B","Didn't you say you had a client visit tomorrow morning?","Ты же говорил, что у тебя завтра утром визит к клиенту?","내일 아침에 고객 방문 있다고 하지 않았어요?", True),
 ],
 "notes": [
  N("Отвечая на отрицательный вопрос, англичане ориентируются на факт: Yes, I did (говорил) / No, I didn't (не говорил). Не отвечайте Yes в смысле «да, не говорил».",
    "부정 의문문에는 사실 기준으로 대답해요. 말했으면 Yes, I did, 안 했으면 No, I didn't예요. 한국어처럼 '네(안 했어요)'의 뜻으로 Yes라고 하면 반대 의미가 돼요."),
  N("Мягче: I thought you said… — «Мне казалось, ты говорил…». Подходит для клиентов и начальства, звучит без упрёка.",
    "I thought you said...는 '~라고 하신 줄 알았어요'라는 더 부드러운 표현이에요. 고객이나 상사에게는 이쪽이 따지는 느낌이 덜해요."),
  N("После didn't — базовая форма: Didn't you say ✓, Didn't you said ✗. В придаточном безопаснее прошедшее время: you were, it was.",
    "didn't 뒤에는 동사원형 say를 써요. Didn't you said는 틀려요. 뒤 문장은 과거형(you were, it was)으로 맞추는 게 안전해요."),
 ],
 "quiz": [
  BUILD("Ты же говорил, что любишь острое?","매운 음식 좋아한다고 하지 않았어?","Didn't you say you liked spicy food?",["told","do","likes"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "Didn't you say you were free tonight?","Didn't you said you were free tonight?",
       "После didn't нужен глагол в базовой форме: say, а не said.",
       "didn't 뒤에는 과거형이 아니라 동사원형 say가 와요."),
 ],
}

L[66] = {
 "key": ["What kind of"],
 "meaning": N("«Какой (нормальный) человек так делает?» — риторический вопрос, в котором звучит возмущение или недоумение чужим поступком. Ответа никто не ждёт. Между What kind of и does that ставится существительное: person, company, hotel; вместо does that можно взять другой глагол в 3-м лице: says that, doesn't have…",
              "'무슨 사람이 그래?'처럼 남의 행동이 어이없거나 황당할 때 쓰는 수사 의문문이에요. 대답을 기대하고 묻는 게 아니에요. What kind of 뒤에 person, company, hotel 같은 명사를 넣고, does that 대신 says that처럼 다른 동사의 3인칭 단수형을 써도 돼요."),
 "work": [
  E("What kind of distributor ignores emails for two weeks?","Какой дистрибьютор две недели не отвечает на письма?","무슨 대리점이 2주 동안 메일에 답을 안 해요?"),
  E("What kind of company changes the tender specs overnight?","Какая компания меняет условия тендера за одну ночь?","무슨 회사가 하룻밤 사이에 입찰 사양을 바꿔요?"),
  E("What kind of dealer installs a system and doesn't train anyone?","Какой дилер ставит аппарат и никого не обучает?","무슨 대리점이 장비를 설치해 놓고 교육도 안 해요?"),
  E("What kind of courier loses spare parts twice in a month?","Что это за курьерская служба, которая дважды за месяц теряет запчасти?","무슨 택배 회사가 한 달에 두 번이나 부품을 잃어버려요?"),
 ],
 "life": [
  E("What kind of hotel doesn't have hot water?","Что это за отель без горячей воды?","무슨 호텔이 온수가 안 나와?"),
  E("What kind of restaurant charges for tap water?","Что это за ресторан, где берут деньги за воду из-под крана?","무슨 식당이 수돗물 값을 받아?"),
  E("What kind of person parks across two spots?","Кто вообще так паркуется — сразу на два места?","무슨 사람이 주차를 두 칸에 걸쳐서 해?"),
  E("What kind of gym closes on Sundays?","Что это за спортзал, который закрыт по воскресеньям?","무슨 헬스장이 일요일에 문을 닫아?"),
 ],
 "dialogue": [
  D("A","My neighbor parked in my spot again.","Сосед опять встал на моё место.","옆집 사람이 또 제 자리에 주차했어요."),
  D("B","Again? What kind of person does that every day?","Опять? Кто так делает каждый день?","또요? 무슨 사람이 매일 그래요?"),
  D("A","And he left a note saying it was my fault.","И ещё оставил записку, что я сам виноват.","게다가 제 잘못이라고 쪽지까지 남겼어요."),
  D("B","Seriously? What kind of neighbor does that?","Серьёзно? Что это за сосед такой?","진짜요? 무슨 이웃이 그래요?", True),
 ],
 "notes": [
  N("Это не настоящий вопрос: интонация идёт вниз, ударение — на kind или на существительном.",
    "진짜 질문이 아니라서 끝을 내려 말하고, kind나 명사에 힘을 줘요."),
  N("Тон резкий. О третьих лицах — нормально, но в лицо собеседнику (What kind of person are you?) это почти оскорбление.",
    "꽤 센 표현이에요. 제3자 얘기할 때는 괜찮지만, 상대에게 직접 What kind of person are you?라고 하면 거의 모욕처럼 들려요."),
  N("Без возмущения What kind of… — обычный вопрос: What kind of music do you like? Отличают контекст и интонация.",
    "감정 없이 쓰면 What kind of music do you like?처럼 평범한 질문이에요. 맥락과 억양으로 구분해요."),
 ],
 "quiz": [
  BUILD("Что за отель без Wi-Fi?","무슨 호텔에 와이파이가 없어요?","What kind of hotel doesn't have Wi-Fi?",["sort","don't","has"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "What kind of person does that?","What kind of person do that?",
       "Существительное в единственном числе — значит, глагол с -s: does.",
       "단수 명사가 주어이므로 does를 써요."),
 ],
}

L[67] = {
 "key": ["Who would"],
 "meaning": N("«Кто вообще станет…?» — риторический вопрос, в котором уже спрятан ответ: никто в здравом уме. Would добавляет гипотетичность: «кому бы пришло в голову». После Who would — глагол в базовой форме, часто с this/that: Who would buy this?",
              "'이걸 누가 ~하겠어?'라는 뜻으로, 사실상 '아무도 안 할 거야'라는 의미를 담은 수사 의문문이에요. would가 '그럴 사람이 있을까' 하는 가정의 느낌을 줘요. Who would 뒤에는 동사원형이 오고, 끝에 this나 that을 붙여 대상을 가리키는 경우가 많아요."),
 "work": [
  E("Who would buy equipment without a warranty?","Кто станет покупать оборудование без гарантии?","보증도 없는 장비를 누가 사겠어요?"),
  E("Who would schedule a video call at 3 a.m.?","Кто вообще назначает созвон на три часа ночи?","누가 새벽 3시에 화상회의를 잡아요?"),
  E("Who would sign a contract with no payment terms?","Кто подпишет контракт без условий оплаты?","결제 조건도 없는 계약서에 누가 사인하겠어요?"),
  E("Who would've thought the check-up center would be this busy?","Кто бы мог подумать, что в чекап-центре будет столько людей?","검진센터가 이렇게 바쁠 줄 누가 알았겠어요?"),
 ],
 "life": [
  E("Who would pay that much for a coffee?","Кто станет платить столько за кофе?","커피 한 잔에 누가 그 돈을 내?"),
  E("Who would go swimming in this weather?","Кто пойдёт купаться в такую погоду?","이런 날씨에 누가 수영을 해?"),
  E("Who would put pineapple on a hot dog?","Кому придёт в голову класть ананас в хот-дог?","핫도그에 파인애플을 누가 넣어?"),
  E("Who would get up at five on a Saturday?","Кто станет вставать в пять утра в субботу?","토요일에 누가 새벽 5시에 일어나?"),
 ],
 "dialogue": [
  D("A","Look at this jacket. It's two thousand dollars.","Смотри, куртка. Две тысячи долларов.","이 재킷 좀 봐요. 2천 달러래요."),
  D("B","Who would pay that for a jacket?","Кто станет платить такие деньги за куртку?","누가 재킷 하나에 그 돈을 내요?"),
  D("A","Apparently, it's sold out in three colors.","Говорят, три цвета уже распродали.","근데 세 가지 색이 벌써 품절이래요."),
  D("B","Wow. Who would've guessed people would buy this?","Ничего себе. Кто бы мог подумать, что это покупают?","와. 이걸 사람들이 살 줄 누가 알았겠어요?", True),
 ],
 "notes": [
  N("Who would've thought…? — устойчивое «Кто бы мог подумать!» о неожиданном, часто приятном результате.",
    "Who would've thought...?는 '누가 알았겠어?'라는 굳어진 표현으로, 뜻밖의(주로 좋은) 결과에 써요."),
  N("Who will buy this? — реальный вопрос «Кто купит?» (например, кто из коллег). Who would… — риторика с оттенком «никто».",
    "Who will buy this?는 '누가 살 거예요?'라는 진짜 질문이에요. Who would...는 '아무도 안 하겠지'라는 수사적인 느낌이에요."),
  N("Не добавляйте to и не ставьте -s: Who would buy ✓, Who would to buy ✗, Who would buys ✗.",
    "would 뒤에는 to나 -s 없이 동사원형만 와요. Who would to buy, Who would buys는 틀려요."),
 ],
 "quiz": [
  BUILD("Кто вообще будет это читать?","이걸 누가 읽겠어요?","Who would read this?",["will","to","reads"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "Who would want to live here?","Who would wants to live here?",
       "После would глагол всегда в базовой форме, без -s.",
       "would 뒤에는 항상 동사원형이 와요."),
 ],
}

L[68] = {
 "key": ["Why don't you just", "Why don't we just"],
 "meaning": N("«Почему бы тебе просто не…?», «Да просто…» — совет, который предлагает самое простое решение. Just подчёркивает: не надо ничего усложнять. В зависимости от интонации звучит дружески или нетерпеливо («ну так возьми и сделай!»). После you — базовая форма глагола.",
              "'그냥 ~하지 그래?'라는 뜻으로, 고민하는 상대에게 가장 간단한 해결책을 제안하는 표현이에요. just가 '복잡하게 생각하지 말고'라는 느낌을 더해요. 억양에 따라 친근한 조언이 되기도 하고, '그냥 좀 해!' 같은 답답함이 되기도 해요."),
 "work": [
  E("Why don't you just email the client directly?","Почему бы тебе просто не написать клиенту напрямую?","그냥 고객한테 직접 메일 보내지 그래요?"),
  E("Why don't you just ask for a deposit up front?","Почему бы просто не попросить предоплату?","그냥 선금을 달라고 하지 그래요?"),
  E("Why don't we just ship the spare parts by air?","Может, просто отправим запчасти авиа?","그냥 부품을 항공으로 보내는 게 어때요?"),
  E("Why don't we just do the training online?","Может, просто проведём обучение онлайн?","그냥 교육을 온라인으로 하는 게 어때요?"),
 ],
 "life": [
  E("Why don't we just order pizza?","Может, просто закажем пиццу?","그냥 피자 시켜 먹을까?"),
  E("Why don't you just go to bed early tonight?","Почему бы тебе просто не лечь сегодня пораньше?","오늘은 그냥 일찍 자지 그래?"),
  E("Why don't you just take the day off?","Почему бы тебе просто не взять выходной?","그냥 하루 쉬지 그래?"),
  E("Why don't you just return it to the store?","Почему бы просто не вернуть это в магазин?","그냥 가게에 반품하지 그래?"),
 ],
 "dialogue": [
  D("A","My flight got canceled and the next one is tomorrow.","Мой рейс отменили, следующий только завтра.","비행기가 취소됐는데 다음 편이 내일이에요."),
  D("B","Why don't you just take the train? It's only three hours.","Почему бы просто не поехать поездом? Всего три часа.","그냥 기차 타지 그래요? 세 시간밖에 안 걸려요."),
  D("A","I'd have to change trains twice, though.","Но там две пересадки.","근데 두 번이나 갈아타야 해요."),
  D("B","Then why don't you just rent a car and drive?","Тогда почему бы просто не взять машину напрокат?","그럼 그냥 차를 빌려서 운전해 가지 그래요?", True),
 ],
 "notes": [
  N("Без just (Why don't you call her?) — нейтральное предложение. С just — «зачем усложнять». Why don't we just…? — предлагаем сделать вместе.",
    "just 없이 쓰면 중립적인 제안이고, just가 들어가면 '복잡하게 생각하지 말고'라는 느낌이 생겨요. 같이 하자고 할 때는 Why don't we just...?를 써요."),
  N("Фраза может звучать нетерпеливо. Начальнику или клиенту лучше: Maybe we could just… / How about…?",
    "말투에 따라 답답해하는 것처럼 들릴 수 있어요. 상사나 고객에게는 Maybe we could just... 또는 How about...?이 무난해요."),
  N("Это не вопрос о причине, поэтому отвечают не Because…, а Good idea! / I already tried that.",
    "이유를 묻는 질문이 아니라서 Because...로 답하지 않아요. Good idea! 또는 I already tried that.처럼 반응해요."),
 ],
 "quiz": [
  BUILD("Почему бы тебе просто не отдохнуть сегодня?","오늘은 그냥 좀 쉬지 그래?","Why don't you just rest today?",["doesn't","to","resting"]),
  PICK("Друг не может выбрать между двумя телефонами. Что сказать?","친구가 휴대폰 두 개 중에 못 고르고 있어요. 뭐라고 할까요?",
       "Why don't you just get both?","Why you don't just get both?",
       "Это вопросительная форма: Why don't you…, а не Why you don't…",
       "의문문 어순이라 Why don't you...가 맞아요."),
 ],
}

L[69] = {
 "key": ["That's because", "that because", "That was because"],
 "meaning": N("«Это потому, что…», «Так это из-за того, что…» — объясняем причину того, о чём только что сказали (часто сам собеседник). That отсылает к предыдущей реплике, после because идёт полное предложение. Не путайте с That's why: That's because называет причину, That's why — следствие.",
              "앞에서 나온 상황에 대해 '그건 ~하니까 그렇지'라고 이유를 설명할 때 써요. that이 방금 말한 내용을 받고, because 뒤에는 주어+동사로 이유를 말해요. 결과를 말하는 That's why와 헷갈리기 쉬운데, That's because는 원인을 말한다는 점이 달라요."),
 "work": [
  E("That's because the detector firmware is out of date.","Это потому, что прошивка детектора устарела.","디텍터 펌웨어가 오래돼서 그래요."),
  E("Maybe that's because our price went up this year.","Может, это потому, что мы в этом году подняли цену.","아마 올해 우리 가격이 올라서 그럴 거예요."),
  E("That's because it's the middle of the night in Mexico City.","Это потому, что в Мехико сейчас глубокая ночь.","지금 멕시코시티가 한밤중이라서 그래요."),
  E("That was because the registration documents were incomplete.","Это было из-за того, что документы на регистрацию были неполными.","등록 서류가 다 안 갖춰져서 그랬던 거예요."),
 ],
 "life": [
  E("That's because you drank coffee at night.","Это потому, что ты пил кофе на ночь.","밤에 커피 마셔서 그렇지."),
  E("That's because you didn't add any salt.","Это потому, что ты совсем не посолил.","소금을 하나도 안 넣어서 그래."),
  E("That's because the baby was up all night.","Это потому, что малыш не спал всю ночь.","아기가 밤새 안 자서 그래요."),
  E("That's because the store is having a big sale.","Это потому, что в магазине большая распродажа.","가게에서 큰 세일을 해서 그래요."),
 ],
 "dialogue": [
  D("A","The client sounded really cold on the phone.","Клиент по телефону был какой-то холодный.","고객이 통화할 때 엄청 냉랭하던데요."),
  D("B","That's because we missed the delivery date.","Это потому, что мы сорвали срок поставки.","납기를 못 맞춰서 그래요."),
  D("A","I see. And why is the CEO in such a bad mood?","Понятно. А почему у директора такое плохое настроение?","그렇군요. 사장님은 왜 저렇게 기분이 안 좋으세요?"),
  D("B","That's because he heard about it this morning.","Это потому, что он узнал об этом сегодня утром.","오늘 아침에 그 얘기를 들으셔서 그래요.", True),
 ],
 "notes": [
  N("Причина и следствие: I left early. That's because I was tired. / I was tired. That's why I left early.",
    "원인과 결과를 구분하세요. I left early. That's because I was tired.(이유) / I was tired. That's why I left early.(결과)"),
  N("That's because of + существительное: That's because of the weather. После because of предложение не ставится.",
    "명사가 올 때는 That's because of the weather처럼 because of를 써요. because of 뒤에는 문장이 오지 않아요."),
  N("Если не уверены в причине, смягчите: Maybe that's because… / It's probably because…",
    "이유가 확실하지 않을 때는 Maybe that's because... 또는 It's probably because...로 부드럽게 말해요."),
 ],
 "quiz": [
  BUILD("Это потому, что ты слишком много работаешь.","그건 네가 일을 너무 많이 해서 그래.","That's because you work too much.",["why","of","so"]),
  PICK("Коллега: «Почему офис пустой?» Ваш ответ:","동료가 '사무실이 왜 텅 비었어요?'라고 물어요. 대답은?",
       "That's because everyone's at the conference.","That's why everyone's at the conference.",
       "Нужно назвать причину пустого офиса — That's because. That's why ввёл бы следствие.",
       "빈 사무실의 이유를 말해야 하므로 That's because가 맞아요. That's why는 결과를 말할 때 써요."),
 ],
}

L[70] = {
 "key": ["This is why"],
 "meaning": N("«Вот поэтому…», «Вот почему…» — говорим, когда то, что происходит сейчас, подтверждает нашу привычку или мнение: «Вот поэтому я всегда беру зонт». Часто с ноткой «я же говорил». This указывает на текущую ситуацию, после why — обычный утвердительный порядок слов.",
              "지금 벌어진 일을 보며 '이래서 ~하는 거야'라고 결론을 내릴 때 써요. 평소 내 행동이나 생각이 옳았다는 걸 확인하는 느낌이라 '거 봐' 하는 뉘앙스가 있어요. why 뒤에는 의문문이 아니라 평서문 어순이 와요."),
 "work": [
  E("This is why we double-check every order.","Вот поэтому мы перепроверяем каждый заказ.","이래서 우리가 주문을 하나하나 다시 확인하는 거예요."),
  E("This is why I always ask for a deposit.","Вот поэтому я всегда прошу предоплату.","이래서 제가 항상 선금을 받는 거예요."),
  E("This is why you should read the tender specs carefully.","Вот почему тендерную документацию надо читать внимательно.","이래서 입찰 사양서를 꼼꼼히 읽어야 하는 거예요."),
  E("This is why we keep spare parts in Almaty.","Вот поэтому мы держим запчасти в Алматы.","이래서 알마티에 부품을 두는 거예요."),
 ],
 "life": [
  E("This is why I always carry an umbrella.","Вот поэтому я всегда ношу с собой зонт.","이래서 내가 항상 우산을 들고 다니는 거야."),
  E("This is why I never shop when I'm hungry.","Вот поэтому я никогда не хожу в магазин голодным.","이래서 배고플 때는 절대 장을 안 보는 거야."),
  E("This is why we should've booked a table.","Вот поэтому надо было бронировать столик.","이래서 예약을 했어야 했어."),
  E("This is why I told you to wear a jacket.","Вот поэтому я говорил тебе надеть куртку.","이래서 내가 겉옷 입으라고 했잖아."),
 ],
 "dialogue": [
  D("A","Oh no, my phone died and I don't have a charger.","Ой, телефон сел, а зарядки нет.","아, 휴대폰 꺼졌는데 충전기가 없어요."),
  D("B","Here, use my power bank. This is why I always carry one.","Держи мой пауэрбанк. Вот поэтому я всегда его ношу.","자, 제 보조배터리 써요. 이래서 항상 들고 다니는 거예요."),
  D("A","You're a lifesaver. I need to get one of these.","Ты меня спас. Надо себе такой купить.","덕분에 살았어요. 저도 하나 사야겠어요."),
  D("B","You should. This is why I make a checklist before every trip.","Купи. Вот поэтому я составляю список перед каждой поездкой.","꼭 사세요. 이래서 저는 출장 전마다 체크리스트를 만들어요.", True),
 ],
 "notes": [
  N("This is why — о том, что происходит прямо сейчас, перед глазами; That's why — о том, что только что прозвучало. Часто они взаимозаменяемы.",
    "This is why는 눈앞에서 벌어지는 일, That's why는 방금 나온 말을 받을 때 주로 써요. 많은 경우 바꿔 써도 괜찮아요."),
  N("После why — прямой порядок слов: This is why I left ✓, This is why did I leave ✗.",
    "why 뒤에는 평서문 어순이 와요. This is why did I leave는 틀려요."),
  N("Is this why…? / So this is why… — «Так вот в чём дело!», когда вы наконец поняли причину.",
    "Is this why...? / So this is why...는 '아, 이래서 그랬구나!' 하고 이유를 뒤늦게 깨달았을 때 써요."),
 ],
 "quiz": [
  BUILD("Вот поэтому я всегда сохраняю резервную копию.","이래서 항상 백업을 해 두는 거야.","This is why I always save a backup.",["because","do","saved"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "This is why I never skip breakfast.","This is why do I never skip breakfast.",
       "После This is why не нужен вспомогательный do: порядок слов прямой.",
       "This is why 뒤에는 do 없이 평서문 어순을 써요."),
 ],
}

L[71] = {
 "key": ["Does that mean", "Does this mean"],
 "meaning": N("«Это значит, что…?», «То есть…?» — уточняем вывод из услышанного: правильно ли я понимаю последствия? Очень полезно на переговорах и в поездках, чтобы не ошибиться. После mean идёт полное предложение, союз that обычно опускают.",
              "상대의 말을 듣고 '그럼 ~라는 거예요?' 하고 결론이나 결과를 확인할 때 써요. 오해를 줄여 주기 때문에 회의, 협상, 여행 중에 아주 유용해요. mean 뒤에는 주어+동사로 된 문장이 오고, that은 보통 생략해요."),
 "work": [
  E("Does that mean we lost the tender?","Это значит, мы проиграли тендер?","그럼 우리가 입찰에서 떨어진 거예요?"),
  E("Does that mean the warranty doesn't cover this?","То есть гарантия на это не распространяется?","그럼 이건 보증 수리가 안 되는 거예요?"),
  E("Just to clarify, does that mean you need a new quotation?","Просто уточню: вам нужно новое КП?","확인차 여쭤보는데, 그럼 견적서를 새로 드려야 하는 거예요?"),
  E("Does this mean the certificate has to be renewed?","Это значит, удостоверение нужно продлевать?","그럼 등록증을 갱신해야 한다는 거예요?"),
 ],
 "life": [
  E("Does that mean the pool is closed today?","То есть бассейн сегодня закрыт?","그럼 오늘 수영장 문 닫은 거예요?"),
  E("Does this mean we're not going camping?","Это значит, мы не едем в поход?","그럼 우리 캠핑 안 가는 거야?"),
  E("Does that mean you like it?","Это значит, тебе нравится?","그럼 마음에 든다는 거야?"),
  E("Does that mean school is canceled tomorrow?","Это значит, завтра уроков не будет?","그럼 내일 학교 안 가는 거야?"),
 ],
 "dialogue": [
  D("A","The factory will be closed next week for the holidays.","На следующей неделе завод закрыт на праздники.","다음 주에 공장이 연휴라 문을 닫아요."),
  D("B","Does that mean the order will ship late?","Это значит, заказ отправят позже?","그럼 주문이 늦게 출고된다는 거예요?"),
  D("A","Only by a few days. We'll ship it on the fourteenth.","Всего на пару дней. Отправим четырнадцатого.","며칠만요. 14일에 출고할 거예요."),
  D("B","Does that mean it'll still arrive before the end of the month?","Значит, до конца месяца всё-таки придёт?","그럼 그래도 월말 전에는 도착한다는 거죠?", True),
 ],
 "notes": [
  N("So you're saying…? — тоже переспрос, но звучит настойчивее, иногда с вызовом. Does that mean…? — нейтральнее и вежливее.",
    "So you're saying...?도 되묻는 표현이지만 더 따지는 느낌이 날 수 있어요. Does that mean...?이 더 중립적이고 정중해요."),
  N("Do you mean…? уточняет смысл слов («ты имеешь в виду…?»). Does that mean…? спрашивает о последствиях.",
    "Do you mean...?은 상대가 한 말의 '뜻'을 확인하고, Does that mean...?은 그로 인한 '결과'를 확인해요."),
  N("Для клиентов добавьте вступление: Just to clarify, does that mean…? — «Просто уточню: это значит…?»",
    "고객에게는 Just to clarify, does that mean...?처럼 '확인차 여쭤보면'을 붙이면 더 정중해요."),
 ],
 "quiz": [
  BUILD("Значит, встреча отменяется?","그럼 회의가 취소된다는 거예요?","Does that mean the meeting is canceled?",["do","means","it"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "Does that mean we can leave early?","Does that means we can leave early?",
       "После does глагол стоит в базовой форме: mean, без -s.",
       "does 뒤에는 -s 없이 동사원형 mean을 써요."),
 ],
}

L[72] = {
 "key": ["Just because", "doesn't mean"],
 "meaning": N("«То, что…, ещё не значит, что…» — спорим с поспешным выводом. Первая часть — факт, вторая — вывод, который из него не следует. Интересная грамматика: вся часть Just because… работает как подлежащее, поэтому сразу идёт doesn't mean, без it.",
              "'~하다고 해서 다 ...한 건 아니야'라고 성급한 결론에 반박할 때 써요. 앞부분은 사실이고, 뒷부분은 그 사실만으로 섣불리 내린 결론이에요. Just because 절 전체가 주어 역할을 하기 때문에 바로 doesn't mean이 이어진다는 점이 특이해요."),
 "work": [
  E("Just because they're a big client doesn't mean they're always right.","То, что они крупный клиент, ещё не значит, что они всегда правы.","큰 고객이라고 해서 항상 옳은 건 아니에요."),
  E("Just because it's cheaper doesn't mean the hospital will buy it.","То, что это дешевле, ещё не значит, что больница это купит.","더 싸다고 해서 병원이 꼭 사는 건 아니에요."),
  E("Just because we won last year doesn't mean we'll win this tender.","То, что мы выиграли в прошлом году, не значит, что выиграем и этот тендер.","작년에 이겼다고 해서 이번 입찰도 이긴다는 법은 없어요."),
  E("Just because the trade show was busy doesn't mean we'll get orders.","То, что на выставке было много народу, ещё не значит, что будут заказы.","전시회에 사람이 많았다고 해서 주문이 들어온다는 건 아니에요."),
 ],
 "life": [
  E("Just because it's on sale doesn't mean you need it.","То, что это со скидкой, ещё не значит, что тебе это нужно.","세일한다고 해서 꼭 필요한 건 아니잖아."),
  E("Just because it's sunny doesn't mean it's warm.","То, что солнечно, ещё не значит, что тепло.","해가 났다고 해서 따뜻한 건 아니야."),
  E("Just because you're tired doesn't mean you can skip the gym.","То, что ты устал, ещё не повод пропускать спортзал.","피곤하다고 해서 운동을 빼먹어도 되는 건 아니야."),
  E("Just because we're brothers doesn't mean we get along.","То, что мы братья, ещё не значит, что мы ладим.","형제라고 해서 사이가 좋은 건 아니에요."),
 ],
 "dialogue": [
  D("A","He hasn't replied in two days. He must hate my proposal.","Он два дня не отвечает. Наверное, ему не понравилось моё предложение.","이틀째 답이 없어요. 제 제안이 엄청 마음에 안 드나 봐요."),
  D("B","Just because he's slow doesn't mean he hates it.","То, что он долго отвечает, не значит, что ему не понравилось.","답이 늦다고 해서 싫어하는 건 아니죠."),
  D("A","Maybe. But the other supplier offered a lower price.","Может быть. Но другой поставщик предложил цену ниже.","그럴 수도 있죠. 근데 다른 업체가 더 낮은 가격을 제시했대요."),
  D("B","Just because their price is lower doesn't mean they'll win.","То, что у них цена ниже, ещё не значит, что они выиграют.","가격이 더 낮다고 해서 그쪽이 따내는 건 아니에요.", True),
 ],
 "notes": [
  N("Вариант с запятой и it (Just because it's cheap, it doesn't mean…) в речи встречается, но короче и естественнее без it.",
    "Just because it's cheap, it doesn't mean...처럼 it을 넣기도 하지만, it 없이 바로 doesn't mean으로 잇는 게 더 깔끔하고 자연스러워요."),
  N("Популярная фраза-принцип: Just because you can doesn't mean you should. Её можно использовать почти как поговорку.",
    "Just because you can doesn't mean you should는 거의 속담처럼 쓰이는 문장이라 통째로 외워 두면 좋아요."),
  N("Если факт уже назван, проще: That doesn't mean… — It's cheap, but that doesn't mean it's bad.",
    "사실을 이미 말했다면 That doesn't mean...으로 간단히 반박해요. It's cheap, but that doesn't mean it's bad."),
 ],
 "quiz": [
  BUILD("То, что он молод, не значит, что он неопытен.","어리다고 해서 경험이 없는 건 아니에요.","Just because he's young doesn't mean he's inexperienced.",["it","so","means"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "Just because it's popular doesn't mean it's good.","Only because it's popular doesn't mean it's good.",
       "Устойчивая конструкция — Just because… doesn't mean. Only because здесь звучит как калька с «только потому».",
       "굳어진 구조는 Just because... doesn't mean이에요. Only because는 이 자리에서 어색해요."),
 ],
}

L[73] = {
 "key": ["being too"],
 "meaning": N("«Я слишком…?», «Я не перегибаю?» — спрашиваем, не ведём ли мы себя сейчас чересчур придирчиво, чувствительно или настойчиво. Be в Continuous (being) описывает временное поведение, а не характер: Am I being too picky? — «я сейчас слишком придираюсь?», а Am I too picky? — «я вообще придира?».",
              "'내가 너무 ~하게 구는 건가?' 하고 지금 내 태도가 지나친지 상대에게 묻는 표현이에요. be동사를 진행형(being)으로 쓰면 원래 성격이 아니라 지금 이 순간의 행동을 말해요. Am I too picky?는 '나 원래 까다로워?', Am I being too picky?는 '나 지금 너무 까다롭게 굴어?'라는 차이가 있어요."),
 "work": [
  E("Am I being too direct with the client?","Я не слишком прямолинеен с клиентом?","제가 고객한테 너무 직설적으로 말하는 걸까요?"),
  E("Was I being too pushy about the payment?","Я не слишком давил насчёт оплаты?","제가 대금 얘기로 너무 밀어붙였나요?"),
  E("Am I being too cautious about this new dealer?","Я не перестраховываюсь с этим новым дилером?","이번 신규 대리점한테 제가 너무 조심스럽게 구는 걸까요?"),
  E("Am I being too hard on the new guy on my team?","Я не слишком строг к новичку в команде?","제가 우리 팀 신입한테 너무 엄하게 구는 건가요?"),
 ],
 "life": [
  E("Was I being too strict with the kids yesterday?","Я вчера не был слишком строг с детьми?","어제 내가 애들한테 너무 엄했나?"),
  E("Sorry, am I being too loud?","Ой, я слишком громко?","미안, 내가 너무 시끄럽게 굴었나?"),
  E("Am I being too cheap about the gift?","Я не слишком экономлю на подарке?","내가 선물 갖고 너무 짠돌이처럼 구는 건가?"),
  E("Am I being too protective of my daughter?","Я не слишком опекаю дочь?","내가 딸을 너무 과보호하는 건가?"),
 ],
 "dialogue": [
  D("A","Why did you ask for a different room?","Почему ты попросил другой номер?","호텔 방은 왜 바꿔 달라고 했어요?"),
  D("B","It smelled like smoke. Am I being too picky?","Там пахло дымом. Я слишком придираюсь?","담배 냄새가 났거든요. 제가 너무 까다로운가요?"),
  D("A","Not at all. You're paying for a non-smoking room.","Вовсе нет. Ты платишь за номер для некурящих.","전혀요. 금연 객실 값을 냈잖아요."),
  D("B","True. But I also asked for a new pillow. Am I being too fussy?","Это да. Но я ещё и подушку новую попросил. Я не слишком капризничаю?","그렇죠. 근데 베개도 새로 달라고 했거든요. 제가 너무 유난인가요?", True),
 ],
 "notes": [
  N("being работает только с прилагательными о поведении (rude, picky, loud, paranoid), но не о внешности или состоянии: Am I being too tall ✗.",
    "being은 rude, picky, loud, paranoid처럼 행동을 나타내는 형용사와만 써요. Am I being too tall처럼 외모나 상태에는 쓰지 않아요."),
  N("Типичные ответы: No, not at all. / Maybe a little. Ответ тоже в Continuous: You're being too hard on yourself.",
    "대답은 No, not at all. / Maybe a little.처럼 해요. You're being too hard on yourself처럼 진행형으로 받아 줄 수도 있어요."),
  N("О прошлом — Was I being too…? Полезно после переговоров: Was I being too aggressive in there?",
    "지난 일은 Was I being too...?로 물어요. 협상 끝나고 Was I being too aggressive in there?처럼 쓰기 좋아요."),
 ],
 "quiz": [
  BUILD("Я слишком строг к себе?","내가 나 자신한테 너무 엄하게 구는 건가?","Am I being too hard on myself?",["been","so","me"]),
  PICK("«Я сейчас слишком настойчив?» Что звучит естественно?","'내가 지금 너무 몰아붙이나?' 어느 쪽이 자연스러울까요?",
       "Am I being too pushy?","Am I too being pushy?",
       "Порядок: Am I + being + too + прилагательное.",
       "어순은 Am I + being + too + 형용사예요."),
 ],
}

L[74] = {
 "key": ["It's not like", "It wasn't like"],
 "meaning": N("«Не то чтобы…», «Я же не…» — отметаем преувеличение: ситуация не настолько серьёзна или особенна. Звучит то как утешение («чего волноваться, ведь…»), то как досадное оправдание («я же не нарочно»). После like — полное предложение: It's not like I'm asking for a lot.",
              "'~하는 것도 아닌데'라는 뜻으로, 상황이 그렇게 대단하거나 심각한 게 아니라고 말할 때 써요. '그렇게 걱정할 필요 없잖아'라는 위로가 되기도 하고, '내가 무슨 ~하는 것도 아니고' 같은 투덜거림이 되기도 해요. like 뒤에는 주어+동사의 완전한 문장이 와요."),
 "work": [
  E("It's not like the client signed anything yet.","Клиент же ещё ничего не подписал.","고객이 아직 뭘 서명한 것도 아니잖아요."),
  E("Relax. It's not like the tender closes tomorrow.","Расслабься. Тендер же не завтра закрывается.","진정해요. 입찰 마감이 내일인 것도 아닌데요."),
  E("It's not like we can lower the price again.","Мы же не можем снова снизить цену.","가격을 또 내릴 수 있는 것도 아니잖아요."),
  E("It wasn't like we had much time to prepare the demo.","Не то чтобы у нас было много времени на подготовку демо.","데모 준비할 시간이 많았던 것도 아니었잖아요."),
 ],
 "life": [
  E("It's not like we see each other every day.","Мы же не каждый день видимся.","우리가 매일 보는 것도 아니잖아."),
  E("Just buy it. It's not like you can't afford it.","Да купи уже. Ты же можешь себе это позволить.","그냥 사. 돈이 없는 것도 아니잖아."),
  E("Take the last slice. It's not like I'm counting.","Бери последний кусок. Я же не считаю.","마지막 조각 먹어. 내가 세고 있는 것도 아닌데."),
  E("It's not like we're going anywhere fancy.","Мы же не в какое-то шикарное место идём.","어디 좋은 데 가는 것도 아니잖아."),
 ],
 "dialogue": [
  D("A","I feel bad for missing your birthday dinner.","Мне стыдно, что я пропустил твой ужин на день рождения.","생일 저녁 못 가서 너무 미안해."),
  D("B","Don't worry. It's not like you missed it on purpose.","Не переживай. Ты же не нарочно.","괜찮아. 일부러 안 온 것도 아닌데."),
  D("A","Still, I should have called.","И всё-таки надо было позвонить.","그래도 전화는 했어야 했는데."),
  D("B","Really, it's fine. It's not like it's my last birthday.","Правда, всё нормально. Это же не последний мой день рождения.","진짜 괜찮아. 이번이 마지막 생일인 것도 아니고.", True),
 ],
 "notes": [
  N("Не путайте с It doesn't look like… — «не похоже, что…»: It doesn't look like rain. It's not like… — «дело же не в том, что…».",
    "It doesn't look like...는 '~할 것 같지 않아'라는 뜻이에요(It doesn't look like rain). It's not like...는 '~하는 것도 아니잖아'로 의미가 달라요."),
  N("Интонация решает всё: утешение (It's not like it's your fault) или раздражённое оправдание (It's not like I did it on purpose!).",
    "억양이 중요해요. It's not like it's your fault는 위로, It's not like I did it on purpose!는 짜증 섞인 해명이 돼요."),
  N("Близкий вариант Not that…: Not that I care, but… — «Не то чтобы мне было важно, но…».",
    "비슷한 표현으로 Not that...이 있어요. Not that I care, but...은 '별로 신경 쓰는 건 아닌데...'라는 뜻이에요."),
 ],
 "quiz": [
  BUILD("Это же не так уж далеко.","그렇게 먼 것도 아니잖아.","It's not like it's that far.",["look","doesn't","is"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "Relax, it's not like it's a big deal.","Relax, it's not like is a big deal.",
       "После It's not like нужно полное предложение с подлежащим: it's a big deal.",
       "It's not like 뒤에는 주어가 있는 완전한 문장(it's a big deal)이 와야 해요."),
 ],
}

L[75] = {
 "key": ["didn't mean to"],
 "meaning": N("«Я не хотел…», «Я не нарочно» — извиняемся или объясняем, что результат получился случайно. После mean to — базовая форма глагола; часто вместе с sorry: Sorry, I didn't mean to wake you. Частая ошибка — I didn't want to…: это «мне не хотелось», а не «это вышло случайно».",
              "'~하려던 게 아니었는데'라는 뜻으로, 의도치 않은 결과에 대해 사과하거나 해명할 때 써요. mean to 뒤에는 동사원형이 오고, Sorry와 함께 쓰는 경우가 아주 많아요. I didn't want to는 '하기 싫었다'는 뜻이라, 실수였다고 말하려면 I didn't mean to를 써야 해요."),
 "work": [
  E("Oops, I didn't mean to cc the whole team.","Ой, я не хотел ставить в копию всю команду.","앗, 팀 전체를 참조로 넣으려던 게 아니었는데."),
  E("I didn't mean to sound so negative in the meeting.","Я не хотел звучать так негативно на встрече.","회의에서 그렇게 부정적으로 말하려던 게 아니었어요."),
  E("Sorry, I didn't mean to send the old price list.","Извините, я не хотел отправлять старый прайс.","죄송해요, 예전 가격표를 보내려던 게 아니었어요."),
  E("I didn't mean to call so late. I forgot the time difference.","Я не хотел звонить так поздно — забыл про разницу во времени.","이렇게 늦게 전화하려던 게 아니었어요. 시차를 깜빡했네요."),
 ],
 "life": [
  E("Sorry, I didn't mean to wake you up.","Извини, я не хотел тебя будить.","미안, 깨우려던 건 아니었어."),
  E("I didn't mean to hurt your feelings.","Я не хотел тебя обидеть.","네 기분 상하게 하려던 건 아니었어."),
  E("Sorry, I didn't mean to eat your leftovers.","Прости, я не нарочно доел твои остатки.","미안, 네가 남겨 둔 음식 먹으려던 건 아니었어."),
  E("Sorry, I didn't mean to take your seat.","Извините, я не хотел занимать ваше место.","죄송해요, 자리를 뺏으려던 건 아니었어요."),
 ],
 "dialogue": [
  D("A","Hey, you just spilled coffee on my notes!","Эй, ты только что пролил кофе на мои записи!","야, 방금 내 노트에 커피 쏟았잖아!"),
  D("B","Oh no, I'm so sorry. I didn't mean to.","Ой, прости, пожалуйста. Я не нарочно.","어머, 정말 미안해. 일부러 그런 거 아니야."),
  D("A","It's okay. I have a copy on my laptop.","Ничего. У меня есть копия в ноутбуке.","괜찮아. 노트북에 복사본 있어."),
  D("B","Phew. I didn't mean to ruin your presentation.","Фух. Я не хотел испортить тебе презентацию.","휴. 네 발표를 망치려던 건 아니었어.", True),
 ],
 "notes": [
  N("didn't mean to — «вышло случайно»; didn't want to — «не хотел, не было желания»: I didn't want to go, but I went.",
    "didn't mean to는 '의도하지 않았다', didn't want to는 '원하지 않았다(하기 싫었다)'예요. I didn't want to go, but I went.처럼 써요."),
  N("Короткий ответ без глагола: Sorry, I didn't mean to. — to в конце обязательно остаётся.",
    "동사를 생략해도 Sorry, I didn't mean to.처럼 끝에 to는 꼭 남겨요."),
  N("I didn't mean it. — «Я не это имел в виду / сказал сгоряча»; относится к словам, а не к действию.",
    "I didn't mean it.은 '진심이 아니었어, 홧김에 한 말이야'라는 뜻으로, 행동이 아니라 말에 대해 써요."),
 ],
 "quiz": [
  BUILD("Я не хотел тебя напугать.","널 놀라게 하려던 건 아니었어.","I didn't mean to scare you.",["want","scared","for"]),
  PICK("Вы случайно наступили кому-то на ногу. Что сказать?","실수로 남의 발을 밟았어요. 뭐라고 할까요?",
       "Sorry, I didn't mean to step on your foot.","Sorry, I didn't want to step on your foot.",
       "Речь о случайности — didn't mean to. Didn't want to звучит как «мне не хотелось».",
       "실수였다는 뜻이므로 didn't mean to가 맞아요. didn't want to는 '하기 싫었다'로 들려요."),
 ],
}

L[76] = {
 "key": ["didn't know"],
 "meaning": N("«Я не знал, что…», «Надо же, а я и не знал» — реагируем на новую информацию: удивление, а иногда лёгкое извинение. После know — придаточное, обычно в прошедшем времени: I didn't know you were married. Можно и с вопросительным словом: I didn't know where to go.",
              "새로 알게 된 사실에 '~한 줄 몰랐네' 하고 반응하는 표현이에요. 놀라움을 나타내기도 하고, 몰라서 실수했을 때 가벼운 사과가 되기도 해요. know 뒤의 문장은 시제를 맞춰 과거형으로 쓰는 게 일반적이고(you were), how to나 where to 같은 의문사구도 올 수 있어요."),
 "work": [
  E("I didn't know the tender deadline was moved up.","Я не знал, что срок подачи на тендер перенесли на раньше.","입찰 마감이 앞당겨진 줄 몰랐어요."),
  E("I didn't know the distributor had a service team in Lima.","Я не знал, что у дистрибьютора есть сервисная команда в Лиме.","대리점이 리마에 서비스팀이 있는 줄 몰랐어요."),
  E("Sorry, I didn't know you were on a call with Mexico.","Извини, я не знал, что ты на созвоне с Мексикой.","미안해요, 멕시코랑 통화 중인 줄 몰랐어요."),
  E("I didn't know customs needed the original certificate.","Я не знал, что таможне нужен оригинал сертификата.","세관에서 원본 증명서가 필요한 줄 몰랐어요."),
 ],
 "life": [
  E("I didn't know you played the guitar.","Я не знал, что ты играешь на гитаре.","너 기타 치는 줄 몰랐어."),
  E("I didn't know it was your birthday.","Я не знал, что у тебя день рождения.","오늘 네 생일인 줄 몰랐어."),
  E("Sorry, I didn't know this seat was taken.","Извините, я не знал, что это место занято.","죄송해요, 자리 있는 줄 몰랐어요."),
  E("I didn't know this place existed.","Я и не знал, что тут есть такое место.","이런 데가 있는 줄 몰랐네."),
 ],
 "dialogue": [
  D("A","I'll be in Almaty next week for a trade show.","На следующей неделе я буду в Алматы на выставке.","다음 주에 전시회 때문에 알마티에 가요."),
  D("B","Really? I didn't know you covered Kazakhstan too.","Правда? Я не знал, что ты и Казахстан ведёшь.","정말요? 카자흐스탄도 담당하시는 줄 몰랐어요."),
  D("A","Yes, since last year. I go there about four times a year.","Да, с прошлого года. Езжу туда раза четыре в год.","네, 작년부터요. 1년에 네 번 정도 가요."),
  D("B","Wow, I didn't know you traveled that much.","Ого, я не знал, что ты столько ездишь.","와, 그렇게 출장을 많이 다니시는 줄 몰랐어요.", True),
 ],
 "notes": [
  N("I don't know — не знаю сейчас; I didn't know — не знал до этой минуты, а теперь знаю. Услышав новость, говорите I didn't know.",
    "I don't know는 '지금 모른다', I didn't know는 '방금까지 몰랐다(이제 알았다)'예요. 새 소식을 들었을 때는 I didn't know를 써요."),
  N("Согласование времён: I didn't know you were here — даже если вы здесь сейчас. Present (you are) в речи встречается, но прошедшее естественнее.",
    "I didn't know you were here처럼 지금도 사실인 내용이라도 과거형으로 맞추는 게 자연스러워요."),
  N("Вежливое извинение за незнание: Oh, I'm sorry, I didn't know. Сильное удивление: I had no idea! — «Понятия не имел!»",
    "몰라서 실례했을 때는 Oh, I'm sorry, I didn't know. 더 크게 놀랐을 때는 I had no idea!(전혀 몰랐어요!)라고 해요."),
 ],
 "quiz": [
  BUILD("Я не знал, что ты здесь живёшь.","여기 사시는 줄 몰랐어요.","I didn't know you lived here.",["don't","living","are"]),
  PICK("Коллега: «Я вчера вернулся из Бразилии». Ваша реакция:","동료가 '어제 브라질에서 돌아왔어요'라고 해요. 반응은?",
       "Oh, I didn't know you went to Brazil.","Oh, I don't know you went to Brazil.",
       "Вы не знали до этого момента, а теперь знаете — значит, didn't know.",
       "방금까지 몰랐다가 알게 된 것이므로 didn't know를 써요."),
 ],
}

L[77] = {
 "key": ["don't remember", "doesn't remember", "Do you remember"],
 "meaning": N("«Не помню, чтобы я…» — у нас нет воспоминания о каком-то действии в прошлом; часто это вежливое сомнение, что оно вообще было. Remember + -ing — о том, что уже случилось. Remember + to — о том, что нужно не забыть сделать: Remember to call him.",
              "'~한 기억이 없는데'라는 뜻으로, 과거에 그런 일을 한 기억이 없다고 말할 때 써요. 상대 말에 은근히 '그런 적 없는 것 같은데' 하고 반박하는 느낌도 있어요. remember 뒤에 -ing가 오면 이미 한 일, to+동사원형이 오면 앞으로 해야 할 일을 기억하는 거라 의미가 완전히 달라져요."),
 "work": [
  E("I don't remember agreeing to free shipping.","Не помню, чтобы я соглашался на бесплатную доставку.","무료 배송에 동의한 기억은 없는데요."),
  E("I don't remember seeing that clause in the contract.","Не помню, чтобы видел этот пункт в контракте.","계약서에서 그 조항을 본 기억이 없는데요."),
  E("Do you remember sending them the updated quote?","Ты помнишь, отправлял ли им обновлённое КП?","그쪽에 수정 견적서 보낸 거 기억나요?"),
  E("Our distributor doesn't remember getting the invoice.","Дистрибьютор не помнит, чтобы получал инвойс.","대리점은 인보이스를 받은 기억이 없대요."),
 ],
 "life": [
  E("I don't remember locking the door.","Не помню, чтобы я запирал дверь.","문 잠근 기억이 없는데."),
  E("Do you remember turning off the stove?","Ты помнишь, выключал ли плиту?","가스레인지 끈 거 기억나?"),
  E("My son doesn't remember falling asleep in the car.","Сын не помнит, как уснул в машине.","아들은 차에서 잠든 기억이 없대요."),
  E("Excuse me, I don't remember ordering this.","Извините, я не помню, чтобы это заказывал.","저기요, 이거 주문한 기억이 없는데요."),
 ],
 "dialogue": [
  D("A","You promised to give me a discount last time.","В прошлый раз вы обещали мне скидку.","지난번에 할인해 주신다고 약속하셨잖아요."),
  D("B","Hmm, I don't remember promising that.","Хм, не помню, чтобы я такое обещал.","음, 그런 약속을 한 기억이 없는데요."),
  D("A","You did! At the dinner in Moscow.","Обещали! На ужине в Москве.","하셨어요! 모스크바 저녁 자리에서요."),
  D("B","Really? I don't remember talking about prices that night.","Правда? Не помню, чтобы мы в тот вечер говорили о ценах.","그래요? 그날 밤에 가격 얘기를 한 기억이 없는데요.", True),
 ],
 "notes": [
  N("remember -ing — помнить то, что было: I remember meeting her. remember to — не забыть сделать: Remember to lock the door.",
    "remember -ing는 이미 한 일을 기억하는 것(I remember meeting her), remember to는 할 일을 잊지 않는 것(Remember to lock the door)이에요."),
  N("Мягкое возражение: I don't remember -ing звучит вежливее, чем прямое I didn't say that. Удобно в переговорах.",
    "I don't remember -ing는 I didn't say that처럼 딱 잘라 말하는 것보다 훨씬 부드러운 반박이라 협상할 때 유용해요."),
  N("Тот же принцип у forget: I'll never forget meeting you (было) / Don't forget to call (надо сделать).",
    "forget도 같아요. I'll never forget meeting you는 이미 한 일, Don't forget to call은 해야 할 일이에요."),
 ],
 "quiz": [
  BUILD("Не помню, чтобы я отправлял это письмо.","그 메일 보낸 기억이 없어요.","I don't remember sending that email.",["to","send","sent"]),
  PICK("«Я не помню, чтобы видел его на встрече»","'회의에서 그 사람을 본 기억이 없어요'는?",
       "I don't remember seeing him at the meeting.","I don't remember to see him at the meeting.",
       "Речь о том, что (не) было в прошлом, — нужна форма -ing. Remember to — о будущем действии.",
       "과거에 한 일에 대한 기억이므로 -ing를 써요. remember to는 앞으로 할 일이에요."),
 ],
}

L[78] = {
 "key": ["something to", "anything to", "nothing to"],
 "meaning": N("«Мне нужно кое-что…», «У меня есть что…»: I have something to tell you — «Мне надо тебе кое-что сказать». Something + to + глагол — «что-то, что нужно или можно сделать». В вопросах и отрицаниях — anything to, а «нечего» — nothing to: I have nothing to wear.",
              "'~할 게 있어'라는 뜻으로, something 뒤에 to+동사원형을 붙여 '할 것, 말할 것, 보여 줄 것'을 표현해요. I have something to tell you처럼 무언가를 꺼내기 전에 분위기를 잡는 말로도 자주 써요. 의문문이나 부정문에서는 anything to, '~할 게 없다'는 nothing to로 바꿔 말해요."),
 "work": [
  E("I have something to tell you about the Peru tender.","Мне нужно кое-что рассказать тебе о тендере в Перу.","페루 입찰 건으로 할 얘기가 있어요."),
  E("I have something to finish before the call with Brazil.","Мне нужно кое-что доделать до созвона с Бразилией.","브라질이랑 통화하기 전에 끝낼 게 있어요."),
  E("Do you have anything to add before I report to the executives?","Хотите что-то добавить, пока я не доложил руководству?","임원분들께 보고하기 전에 덧붙일 거 있어요?"),
  E("We have nothing to worry about. The payment came in.","Нам не о чем беспокоиться. Оплата пришла.","걱정할 거 하나도 없어요. 대금 들어왔어요."),
 ],
 "life": [
  E("I have nothing to wear to the party.","Мне нечего надеть на вечеринку.","파티에 입고 갈 옷이 없어."),
  E("Is there anything to eat at home?","Дома есть что-нибудь поесть?","집에 먹을 거 있어?"),
  E("Do you have anything to read on the plane?","У тебя есть что почитать в самолёте?","비행기에서 읽을 거 있어?"),
  E("I have something to pick up on the way home.","Мне нужно кое-что забрать по дороге домой.","집에 가는 길에 찾아갈 게 있어."),
 ],
 "dialogue": [
  D("A","Are you free after lunch? I have something to discuss with you.","Ты свободен после обеда? Мне надо кое-что с тобой обсудить.","점심 먹고 시간 돼요? 상의할 게 있어요."),
  D("B","Sure. Is it about the Brazil project?","Конечно. Это насчёт бразильского проекта?","그럼요. 브라질 프로젝트 건이에요?"),
  D("A","Yes, and I also have some good news.","Да, и ещё у меня хорошие новости.","네, 그리고 좋은 소식도 있어요."),
  D("B","Great. I have something to show you too, so let's meet at two.","Отлично. Мне тоже есть что тебе показать, давай встретимся в два.","좋아요. 저도 보여 드릴 게 있으니까 두 시에 봬요.", True),
 ],
 "notes": [
  N("something — в утверждении, anything — в вопросе и с not: I don't have anything to do = I have nothing to do.",
    "평서문에는 something, 의문문과 부정문에는 anything을 써요. I don't have anything to do는 I have nothing to do와 같은 뜻이에요."),
  N("I have something to tell you звучит интригующе, иногда тревожно. Чтобы успокоить собеседника: It's nothing bad, but I have something to tell you.",
    "I have something to tell you는 듣는 사람을 긴장시킬 수 있어요. It's nothing bad, but...(나쁜 얘기는 아닌데)을 앞에 붙이면 부드러워요."),
  N("Не теряйте to: something to eat ✓, something eat ✗. Предлог в конце сохраняется: something to write with, someone to talk to.",
    "to를 빠뜨리지 마세요. something eat은 틀려요. 전치사도 끝에 남겨요: something to write with, someone to talk to."),
 ],
 "quiz": [
  BUILD("Мне нужно кое-что купить по дороге домой.","집에 가는 길에 살 게 있어요.","I have something to buy on the way home.",["anything","for","buying"]),
  PICK("«Мне нечего делать на выходных»","'주말에 할 게 없어요'는?",
       "I have nothing to do this weekend.","I don't have nothing to do this weekend.",
       "Nothing уже содержит отрицание; с don't получится двойное отрицание. Либо I have nothing, либо I don't have anything.",
       "nothing 자체가 부정이라 don't와 함께 쓰면 이중 부정이 돼요. I have nothing 또는 I don't have anything으로 말해요."),
 ],
}

L[79] = {
 "key": ["left"],
 "meaning": N("have + количество + left — «осталось»: I have two days left — «У меня осталось два дня». Left здесь — причастие от leave, и оно ставится после существительного. Вопрос: How much time do we have left? Похожая конструкция с there: There's only one seat left.",
              "have 뒤에 남은 양을 넣고 끝에 left를 붙이면 '~가 남았어'라는 뜻이 돼요. left는 leave(남기다)의 과거분사로, 명사 뒤에 온다는 점이 핵심이에요. How much time do we have left?처럼 묻거나, There's only one seat left처럼 there 구문으로도 자주 써요."),
 "work": [
  E("We don't have many units left in stock.","На складе осталось немного аппаратов.","재고가 얼마 안 남았어요."),
  E("We have two days left in Lima.","У нас осталось два дня в Лиме.","리마에서 이틀 남았네요."),
  E("How much time do we have left before the tender closes?","Сколько у нас осталось времени до закрытия тендера?","입찰 마감까지 시간이 얼마나 남았어요?"),
  E("The distributor still has thirty percent left to pay.","Дистрибьютору ещё осталось доплатить тридцать процентов.","대리점 잔금이 아직 30% 남았어요."),
 ],
 "life": [
  E("I only have five percent battery left.","У меня осталось всего пять процентов зарядки.","배터리가 5%밖에 안 남았어."),
  E("Do we have any milk left?","У нас осталось молоко?","우유 남은 거 있어?"),
  E("I have no energy left after the gym.","После спортзала у меня совсем не осталось сил.","운동하고 나니까 힘이 하나도 안 남았어."),
  E("How many days do we have left in Osaka?","Сколько дней у нас осталось в Осаке?","오사카에서 며칠 남았지?"),
 ],
 "dialogue": [
  D("A","How many vacation days do you have left?","Сколько у тебя осталось дней отпуска?","휴가 며칠 남았어요?"),
  D("B","Only two. I used most of them in the summer.","Всего два. Почти все потратил летом.","이틀밖에 없어요. 여름에 거의 다 썼거든요."),
  D("A","Same here. I only have one day left for the whole year.","У меня то же самое. На весь год остался один день.","저도요. 올해 하루밖에 안 남았어요."),
  D("B","Well, at least we still have a few weekends left.","Ну, хотя бы несколько выходных у нас ещё осталось.","그래도 아직 주말은 몇 번 남았잖아요.", True),
 ],
 "notes": [
  N("Порядок: have + что + left. I have left two days звучит как «я оставил два дня» — смысл другой.",
    "어순은 have + 남은 것 + left예요. I have left two days라고 하면 '이틀을 남겨 두었다'처럼 다른 뜻이 돼요."),
  N("left vs remaining: There are two tickets remaining — официальнее, как в объявлениях. В разговоре — left.",
    "remaining도 같은 뜻이지만 안내 방송처럼 딱딱한 느낌이에요. 대화에서는 left가 자연스러워요."),
  N("Ничего не осталось: I have nothing left / There's nothing left. Обратный отсчёт: We have an hour left before boarding.",
    "하나도 안 남았을 때는 I have nothing left / There's nothing left. 남은 시간은 We have an hour left before boarding처럼 말해요."),
 ],
 "quiz": [
  BUILD("У нас осталось всего пять минут.","5분밖에 안 남았어요.","We only have five minutes left.",["leave","remain","has"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "I have two days left before the trip.","I have left two days before the trip.",
       "left в значении «оставшийся» ставится после существительного.",
       "'남은'이라는 뜻의 left는 명사 뒤에 와요."),
 ],
}

L[80] = {
 "key": ["only"],
 "meaning": N("only — «только», «всего лишь»: подчёркиваем, что количества или вариантов меньше, чем хотелось бы. Обычно ставится перед глаголом или прямо перед словом, которое ограничивает: I only have five dollars / It only takes ten minutes. Главная ловушка: only уже ограничивает, поэтому not не нужен — I don't have only one значит «у меня не один».",
              "only는 '~밖에 없어, ~만'이라는 뜻으로, 수량이나 범위가 생각보다 적다는 걸 강조해요. 보통 동사 앞이나 제한하려는 말 바로 앞에 놓아요. 한국어 '밖에 없다'의 '없다' 때문에 부정어를 붙이기 쉬운데, only 자체에 제한의 뜻이 있어서 not을 함께 쓰면 뜻이 달라져요."),
 "work": [
  E("The demo unit is only available until Friday.","Демо-аппарат доступен только до пятницы.","데모 장비는 금요일까지만 쓸 수 있어요."),
  E("We only have one engineer in Tashkent right now.","Сейчас у нас в Ташкенте всего один инженер.","지금 타슈켄트에는 엔지니어가 한 명밖에 없어요."),
  E("I only need a minute of your time.","Мне нужна всего минута вашего времени.","잠깐 1분이면 돼요."),
  E("The distributor has only paid half so far.","Дистрибьютор пока заплатил только половину.","대리점이 아직 절반밖에 안 냈어요."),
 ],
 "life": [
  E("I only slept four hours last night.","Я спал всего четыре часа этой ночью.","어젯밤에 네 시간밖에 못 잤어."),
  E("My son only eats chicken and rice.","Мой сын ест только курицу с рисом.","우리 아들은 닭고기랑 밥만 먹어요."),
  E("This shirt was only ten dollars.","Эта рубашка стоила всего десять долларов.","이 셔츠 10달러밖에 안 했어."),
  E("The pharmacy is only open until six.","Аптека работает только до шести.","약국은 여섯 시까지만 해요."),
 ],
 "dialogue": [
  D("A","Can we grab lunch before the meeting?","Успеем пообедать до встречи?","회의 전에 점심 먹을 수 있을까요?"),
  D("B","We only have twenty minutes. How about a sandwich?","У нас всего двадцать минут. Может, сэндвич?","20분밖에 없어요. 샌드위치 어때요?"),
  D("A","Okay. Is there a café nearby?","Ладно. Тут рядом есть кафе?","좋아요. 근처에 카페 있어요?"),
  D("B","There's only one, but it's really good.","Есть только одно, но очень хорошее.","하나밖에 없는데 진짜 괜찮아요.", True),
 ],
 "notes": [
  N("Позиция меняет смысл: Only I saw him (никто, кроме меня) / I only saw him (только видел, но не говорил). В речи only чаще ставят перед глаголом, а смысл уточняют ударением.",
    "위치에 따라 뜻이 달라져요. Only I saw him은 '나만 봤다', I only saw him은 '보기만 했다'예요. 대화에서는 보통 동사 앞에 두고 강세로 뜻을 살려요."),
  N("only vs just: в значении «всего лишь» почти синонимы — It's just/only ten minutes. Just звучит чуть разговорнее и мягче.",
    "'겨우, 단지'의 뜻일 때 only와 just는 거의 같아요. just가 조금 더 구어적이고 부드러워요."),
  N("Не добавляйте not: «у меня только один» — I only have one / I have only one. I don't have only one = «у меня их больше одного».",
    "not을 붙이지 마세요. '하나밖에 없어요'는 I only have one이에요. I don't have only one은 '하나만 있는 게 아니다'라는 뜻이 돼요."),
 ],
 "quiz": [
  BUILD("Это займёт всего пять минут.","5분밖에 안 걸려요.","It only takes five minutes.",["doesn't","not","take"]),
  PICK("«У меня только один чемодан». Как сказать?","'가방이 하나밖에 없어요'는?",
       "I only have one suitcase.","I don't have only one suitcase.",
       "«Только один» — просто only, без not. С not смысл меняется на «не один».",
       "'하나밖에 없다'는 not 없이 only만 써요. not을 넣으면 '하나만 있는 게 아니다'가 돼요."),
 ],
}
