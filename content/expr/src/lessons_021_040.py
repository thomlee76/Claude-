# -*- coding: utf-8 -*-
from _helpers import E, D, N, BUILD, PICK
L = {}

L[21] = {
 "key": ["wonder"],
 "meaning": N("I wonder… — это «размышление вслух»: вам интересно, как обстоят дела, но вы не задаёте прямой вопрос и не ждёте обязательного ответа. После I wonder идёт if/whether или вопросительное слово, а дальше — обычный порядок слов, как в утверждении. Самая частая ошибка — вопросительный порядок: I wonder where is he ✗.",
   "I wonder…는 궁금한 걸 혼잣말처럼 말할 때 씁니다. 상대에게 꼭 답을 달라고 묻는 게 아니라 '~하려나?' 하고 생각을 흘리는 느낌이에요. 뒤에는 if/whether나 의문사가 오고, 그다음은 평서문 어순을 씁니다. I wonder where is he처럼 의문문 어순으로 말하는 실수가 많아요."),
 "work": [
  E("I wonder if the distributor got our new price list.","Интересно, дистрибьютор получил наш новый прайс-лист?","대리점에서 새 가격표 받았으려나?"),
  E("I wonder why customs is holding our shipment again.","Интересно, почему таможня опять держит наш груз.","세관에서 왜 또 우리 화물을 안 내주는 걸까?"),
  E("I wonder whether the hospital will accept our price.","Интересно, согласится ли больница на нашу цену.","병원에서 우리 가격을 받아들이려나?"),
  E("I was wondering if you could send the tender documents today.","Я хотел спросить, не могли бы вы прислать тендерную документацию сегодня.","혹시 오늘 입찰 서류 보내 주실 수 있을까 해서요."),
 ],
 "life": [
  E("I wonder if the store is still open.","Интересно, магазин ещё открыт?","가게 아직 열려 있으려나?"),
  E("I wonder what the kids want for dinner.","Интересно, что дети захотят на ужин.","애들이 저녁으로 뭘 먹고 싶어 하려나?"),
  E("I wonder if it's going to snow this weekend.","Интересно, пойдёт ли на выходных снег.","이번 주말에 눈이 오려나?"),
  E("I wonder how much flights to Osaka are in April.","Интересно, сколько стоят билеты в Осаку в апреле.","4월에 오사카 가는 비행기표가 얼마려나?"),
 ],
 "dialogue": [
  D("A","The meeting's been moved again.","Встречу опять перенесли.","회의가 또 미뤄졌어요."),
  D("B","Really? I wonder what's going on.","Правда? Интересно, что происходит.","정말요? 무슨 일이려나?"),
  D("A","Maybe the director is still traveling.","Может, директор ещё в командировке.","이사님이 아직 출장 중이신가 봐요."),
  D("B","I wonder when he's coming back.","Интересно, когда он вернётся.","언제 돌아오시려나?", True),
 ],
 "notes": [
  N("Порядок слов как в утверждении: I wonder where he is, I wonder what time it is. Не I wonder where is he и не I wonder what time is it.",
    "의문사 뒤는 평서문 어순입니다. I wonder where he is가 맞고, I wonder where is he는 틀려요."),
  N("I was wondering if you could… — очень вежливая форма просьбы: «я тут подумал, не могли бы вы…». Отлично подходит для писем и разговоров с клиентами.",
    "I was wondering if you could…는 아주 공손한 부탁 표현이에요. '혹시 ~해 주실 수 있을까 해서요'라는 느낌이라 고객에게 쓰기 좋습니다."),
  N("I wonder… — утверждение, поэтому на письме в конце обычно точка, а не вопросительный знак. Сравните: I'm curious — «мне любопытно», звучит более заинтересованно и прямо.",
    "I wonder…는 평서문이라 글로 쓸 때는 보통 물음표 대신 마침표를 찍어요. I'm curious는 '정말 궁금해요'처럼 더 적극적인 느낌입니다."),
 ],
 "quiz": [
  BUILD("Интересно, где он сейчас.","그 사람 지금 어디 있으려나?","I wonder where he is now.",["does","are","if"]),
  PICK("Что звучит правильно?","어느 쪽이 맞을까요?",
       "I wonder where she lives.","I wonder where does she live.",
       "После I wonder + вопросительное слово — прямой порядок слов, без do/does.",
       "I wonder 뒤 의문사절은 평서문 어순이라 does를 쓰지 않아요."),
 ],
}

L[22] = {
 "key": ["hope"],
 "meaning": N("I hope… — надежда на что-то вполне возможное: «надеюсь, всё получится», «только бы не опоздать». После I hope обычно ставят настоящее время даже о будущем (I hope it goes well), а о прошлом — прошедшее (I hope you had a good trip). Не путайте с I wish: wish — о нереальном.",
   "I hope…는 충분히 일어날 수 있는 일을 바랄 때 씁니다. '~해야 할 텐데', '~하면 좋겠다'는 느낌이에요. 미래 일이라도 보통 현재형을 쓰고(I hope it goes well), 지난 일은 과거형을 씁니다. 이루어지기 어려운 일을 바랄 때 쓰는 I wish와 헷갈리지 마세요."),
 "work": [
  E("I hope the demo at the hospital goes well tomorrow.","Надеюсь, завтрашний показ в больнице пройдёт хорошо.","내일 병원 시연이 잘 돼야 할 텐데."),
  E("I hope the registration certificate comes before the tender.","Надеюсь, регистрационное удостоверение успеют выдать до тендера.","입찰 전에 등록증이 나와야 할 텐데."),
  E("I really hope they pay the invoice this month.","Очень надеюсь, что они оплатят счёт в этом месяце.","이번 달에는 꼭 대금을 입금해 줘야 할 텐데."),
  E("I hope you had a good flight to Tashkent.","Надеюсь, вы хорошо долетели до Ташкента.","타슈켄트까지 편하게 잘 오셨길 바라요."),
 ],
 "life": [
  E("I hope it doesn't rain this weekend.","Надеюсь, на выходных не будет дождя.","이번 주말에 비가 안 와야 할 텐데."),
  E("I hope the kids behave at Grandma's.","Надеюсь, дети будут слушаться у бабушки.","애들이 할머니 댁에서 말 잘 들어야 할 텐데."),
  E("I hope they still have my size.","Надеюсь, мой размер ещё остался.","내 사이즈가 아직 남아 있어야 할 텐데."),
  E("I hope I didn't wake you up.","Надеюсь, я тебя не разбудил.","혹시 내가 깨운 건 아니지?"),
 ],
 "dialogue": [
  D("A","Are you ready for the presentation?","Готов к презентации?","발표 준비됐어요?"),
  D("B","Almost. I hope the projector works this time.","Почти. Надеюсь, на этот раз проектор заработает.","거의요. 이번엔 프로젝터가 잘 돼야 할 텐데."),
  D("A","Don't worry, I tested it this morning.","Не волнуйся, я его утром проверил.","걱정 마세요, 아침에 확인해 봤어요."),
  D("B","Thanks. I hope the client shows up on time, too.","Спасибо. Надеюсь, и клиент придёт вовремя.","고마워요. 고객도 제시간에 와야 할 텐데.", True),
 ],
 "notes": [
  N("hope — о реальном и возможном, wish — о нереальном. I hope you can come (вполне может прийти) ↔ I wish you could come (а прийти не получится).",
    "hope는 가능성 있는 일, wish는 현실과 반대이거나 어려운 일에 씁니다. I hope you can come은 올 수도 있는 상황, I wish you could come은 못 오는 상황이에요."),
  N("Короткие ответы: I hope so — «надеюсь, да», I hope not — «надеюсь, нет». Сказать I don't hope so нельзя.",
    "짧게 대답할 때는 I hope so(그러면 좋겠다), I hope not(아니면 좋겠다)을 씁니다. I don't hope so라고는 하지 않아요."),
  N("О будущем после I hope естественнее настоящее время: I hope it goes well. Вариант с will (I hope it will go well) тоже верен, но звучит чуть книжнее.",
    "미래 일이라도 I hope it goes well처럼 현재형이 더 자연스러워요. will을 써도 틀리진 않지만 조금 딱딱하게 들립니다."),
 ],
 "quiz": [
  BUILD("Надеюсь, тебе понравится еда.","음식이 입에 맞아야 할 텐데.","I hope you like the food.",["wish","will","liked"]),
  PICK("«Надеюсь, что нет» — как сказать?","'아니면 좋겠다'는?",
       "I hope not.","I don't hope so.",
       "Отрицание ставится после hope: I hope not. Форма I don't hope so в английском не используется.",
       "부정은 hope 뒤에 not을 붙여 I hope not이라고 해요. I don't hope so는 쓰지 않습니다."),
 ],
}

L[23] = {
 "key": ["Please let"],
 "meaning": N("Please let it be… — маленькая «молитва» себе под нос, когда очень хочется определённого исхода: «только бы это были хорошие новости», «ну пусть будет открыто». Грамматика: let + кто/что + глагол без to (be, work, say). Звучит эмоционально и обычно обращено не к собеседнику, а к судьбе.",
   "Please let it be…는 간절히 바라는 결과가 있을 때 혼잣말처럼 하는 '제발 ~여라'입니다. 상대에게 하는 부탁이라기보다 운명이나 하늘에 비는 느낌이에요. let 뒤에는 대상과 to 없는 동사원형(be, work, say)이 옵니다."),
 "work": [
  E("Please let it be good news from the tender committee.","Только бы от тендерной комиссии были хорошие новости.","제발 입찰 위원회에서 좋은 소식이어라."),
  E("Please let the shipment clear customs today.","Только бы груз сегодня прошёл таможню.","제발 오늘은 화물이 통관돼라."),
  E("Please let it be just a loose cable.","Только бы это был просто отошедший кабель.","제발 그냥 케이블이 헐거운 거여라."),
  E("Please let the video call work this time.","Только бы на этот раз видеосвязь не подвела.","제발 이번엔 화상 회의가 잘 돼라."),
 ],
 "life": [
  E("Please let there be a parking spot.","Только бы нашлось место на парковке.","제발 주차 자리 하나만 있어라."),
  E("Please let it be sunny on Saturday.","Только бы в субботу было солнечно.","제발 토요일엔 날씨가 맑아라."),
  E("Please let the coffee shop be open.","Только бы кофейня была открыта.","제발 카페 문 열었어라."),
  E("Please let my bag be the first one out.","Только бы мой чемодан выехал первым.","제발 내 가방이 제일 먼저 나와라."),
 ],
 "dialogue": [
  D("A","Someone's at the door. Are you expecting anyone?","Кто-то у двери. Ты кого-то ждёшь?","누가 왔는데요. 올 사람 있어요?"),
  D("B","Please let it be the delivery guy. I'm starving.","Только бы это был курьер. Умираю с голоду.","제발 배달원이어라. 배고파 죽겠어요."),
  D("A","I think it's your neighbor.","По-моему, это твой сосед.","이웃 사람 같은데요."),
  D("B","Oh no. Please let it be a quick visit.","О нет. Только бы ненадолго.","아이고. 제발 잠깐만 있다 가라.", True),
 ],
 "notes": [
  N("После let — глагол без to: Please let it be okay. Ошибки: let it to be, let it is.",
    "let 뒤에는 to 없는 동사원형이 옵니다. let it to be나 let it is는 틀린 표현이에요."),
  N("Отрицание — через don't: Please don't let it be my flight — «только бы это был не мой рейс». А Please let me… — совсем другое: просьба разрешить (Please let me help).",
    "부정은 Please don't let it be…로 말해요. Please let me…는 '제가 ~하게 해 주세요'라는 허락 요청이라 의미가 다릅니다."),
  N("Похожие выражения: I hope… — спокойная надежда, Fingers crossed — «держу кулаки», легко и по-дружески. Please let it be… — самое эмоциональное из них.",
    "비슷한 표현으로 I hope…(차분한 바람), Fingers crossed(행운을 빌어, 가볍게)가 있어요. Please let it be…가 그중 가장 간절한 느낌입니다."),
 ],
 "quiz": [
  BUILD("Только бы это был не мой рейс.","제발 내 비행기는 아니어라.","Please don't let it be my flight.",["to","is","not"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Please let it be okay.","Please let it is okay.",
       "После let нужен глагол в начальной форме: be, а не is.",
       "let 뒤에는 동사원형 be를 써야 해요."),
 ],
}

L[24] = {
 "key": ["wish"],
 "meaning": N("I wish… — сожаление о том, чего нет, или мечта о несбыточном: «вот бы…», «жаль, что не…». Главное правило: о настоящем после I wish ставим прошедшее время (I wish I had, I wish I could, I wish it were). Русскому «жаль, что я не знаю» соответствует утвердительное I wish I knew — без отрицания.",
   "I wish…는 현실과 다른 일을 바랄 때 '~면 좋겠다', '~면 좋을 텐데'라는 의미로 씁니다. 지금 일에 대해 말해도 뒤에는 과거형을 써요(I wish I had, I wish I could, I wish it were). 실제로 일어날 가능성이 있는 일이라면 I hope를 씁니다."),
 "work": [
  E("I wish our prices were a little more competitive.","Эх, вот бы наши цены были чуть конкурентнее.","우리 가격이 조금만 더 경쟁력 있으면 좋겠어요."),
  E("I wish I spoke better Spanish for these meetings.","Вот бы мне получше говорить по-испански на этих встречах.","이런 미팅 때문에라도 스페인어를 더 잘하면 좋겠어요."),
  E("I wish we didn't have calls with Mexico at midnight.","Вот бы не было созвонов с Мексикой в полночь.","멕시코랑 자정에 통화 안 해도 되면 좋겠어요."),
  E("I wish the hospital would just make a decision.","Скорее бы больница уже приняла решение.","병원에서 그냥 결정 좀 내려 주면 좋겠어요."),
 ],
 "life": [
  E("I wish I could sleep in tomorrow.","Вот бы завтра выспаться.","내일 늦잠 잘 수 있으면 좋겠다."),
  E("I wish it were a little warmer today.","Жаль, что сегодня не теплее.","오늘 좀 더 따뜻하면 좋겠다."),
  E("I wish I knew how to cook like my mom.","Вот бы мне готовить, как мама.","엄마처럼 요리할 줄 알면 좋겠어."),
  E("I wish I had more time with my kids.","Хотелось бы больше времени проводить с детьми.","애들이랑 보낼 시간이 더 있으면 좋겠어요."),
 ],
 "dialogue": [
  D("A","How was your trip to Almaty?","Как съездил в Алматы?","알마티 출장 어땠어요?"),
  D("B","Great, but short. I wish I had more free time there.","Отлично, но коротко. Жаль, свободного времени было мало.","좋았는데 짧았어요. 자유 시간이 좀 더 있으면 좋았을 텐데요."),
  D("A","Did you get to see the mountains?","Горы-то успел посмотреть?","산은 봤어요?"),
  D("B","Only from the plane. I wish I could go back.","Только из самолёта. Вот бы вернуться туда.","비행기에서만요. 다시 갈 수 있으면 좋겠어요.", True),
 ],
 "notes": [
  N("После I wish — прошедшая форма: I wish I knew (не know), I wish I could (не can). С be в аккуратной речи — were для всех лиц, в разговорной часто was.",
    "I wish 뒤에는 과거형을 씁니다. I wish I knew(know ✗), I wish I could(can ✗). be동사는 원칙적으로 모든 주어에 were를 쓰지만, 회화에서는 was도 많이 써요."),
  N("Реально возможное — через I hope: I hope you get the job. I wish you got the job звучит так, будто шансов нет.",
    "가능성이 있는 일은 I hope를 써요. I wish you got the job이라고 하면 될 가능성이 없다는 뉘앙스가 됩니다."),
  N("I wish + would — недовольство чужим поведением: I wish he would stop calling me. А I wish I had + p.p. — сожаление о прошлом: I wish I had studied harder.",
    "I wish + would는 남의 행동에 대한 불만이에요(I wish he would stop calling me). I wish I had + p.p.는 지난 일에 대한 후회입니다(I wish I had studied harder)."),
 ],
 "quiz": [
  BUILD("Вот бы у меня была машина.","나도 차가 있으면 좋겠다.","I wish I had a car.",["have","will","hope"]),
  PICK("«Жаль, что я не знаю ответа» — что правильно?","'답을 알면 좋을 텐데'는?",
       "I wish I knew the answer.","I wish I know the answer.",
       "После I wish о настоящем нужно прошедшее время: knew.",
       "현재에 대한 바람이라도 I wish 뒤에는 과거형 knew를 써요."),
 ],
}

L[25] = {
 "key": ["worried", "might"],
 "meaning": N("I'm worried (that) … might … — объясняем, чего опасаемся: «боюсь, что может…», «переживаю, как бы не…». might делает опасение мягче и неопределённее, чем will. Не путайте: worried — прилагательное (состояние), поэтому I'm worried, а не I'm worrying.",
   "I'm worried … might …는 '~할까 봐 그래', '~할까 봐 걱정이야'라고 걱정의 이유를 설명할 때 씁니다. might를 쓰면 will보다 '혹시 ~할지도'라는 막연한 느낌이 납니다. worried는 상태를 나타내는 형용사라서 I'm worrying이 아니라 I'm worried라고 해요."),
 "work": [
  E("I'm worried the shipment might miss the tender deadline.","Боюсь, груз может не успеть к сроку тендера.","화물이 입찰 마감에 못 맞출까 봐 걱정돼요."),
  E("I'm worried the distributor might cut prices without asking us.","Боюсь, дистрибьютор может снизить цены без согласования с нами.","대리점이 우리랑 상의도 없이 가격을 내릴까 봐 걱정이에요."),
  E("I'm worried customs might ask for more documents.","Боюсь, таможня может запросить ещё документы.","세관에서 서류를 더 달라고 할까 봐 걱정돼요."),
  E("I'm worried the hospital might not pay on time.","Переживаю, как бы больница не задержала оплату.","병원에서 대금을 제때 안 줄까 봐 걱정이에요."),
 ],
 "life": [
  E("I'm worried it might rain during the picnic.","Боюсь, во время пикника может пойти дождь.","소풍 때 비 올까 봐 걱정이야."),
  E("I'm worried my son might catch a cold.","Переживаю, как бы сын не простудился.","아들이 감기 걸릴까 봐 걱정돼요."),
  E("I'm worried the restaurant might be fully booked.","Боюсь, в ресторане может не оказаться мест.","식당 예약이 꽉 찼을까 봐 걱정이야."),
  E("I'm worried I might fall asleep during the movie.","Боюсь, я могу уснуть на фильме.","영화 보다가 잠들까 봐 걱정이야."),
 ],
 "dialogue": [
  D("A","Why are you leaving so early?","Чего так рано уходишь?","왜 이렇게 일찍 나가요?"),
  D("B","I'm worried the traffic might be bad.","Боюсь, будут пробки.","차 막힐까 봐 그래요."),
  D("A","Your flight isn't until eight, right?","У тебя же рейс только в восемь?","비행기 8시잖아요?"),
  D("B","Yes, but I'm worried I might miss it.","Да, но боюсь на него опоздать.","네, 근데 놓칠까 봐 그래요.", True),
 ],
 "notes": [
  N("Две конструкции: I'm worried (that) + предложение с might и I'm worried about + существительное/-ing: I'm worried about the meeting.",
    "문장으로 말할 때는 I'm worried (that) + 주어 + might, 명사로 말할 때는 I'm worried about + 명사/-ing를 씁니다."),
  N("Русское «боюсь» не всегда I'm afraid: I'm afraid… в английском часто вежливо подаёт плохую новость (I'm afraid we're fully booked). Для настоящей тревоги лучше I'm worried.",
    "I'm afraid…는 '유감이지만'처럼 나쁜 소식을 공손하게 전할 때 자주 쓰여요. 진짜 걱정을 말할 때는 I'm worried가 더 정확합니다."),
  N("might ↔ will: I'm worried it will rain — почти уверен, что пойдёт; I'm worried it might rain — просто есть шанс. Ошибка: I'm worried if… — правильно that или без союза.",
    "will을 쓰면 거의 확실하다는 느낌, might는 가능성이 있다는 느낌이에요. I'm worried if…가 아니라 that을 쓰거나 생략합니다."),
 ],
 "quiz": [
  BUILD("Я боюсь, что могу заболеть.","아플까 봐 걱정돼요.","I'm worried I might get sick.",["about","will","worry"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "I'm worried I might be late.","I'm worrying I might be late.",
       "worried — прилагательное, описывающее состояние; форма I'm worrying здесь не подходит.",
       "worried는 상태를 나타내는 형용사라서 I'm worrying이라고 하지 않아요."),
 ],
}

L[26] = {
 "key": ["What if"],
 "meaning": N("What if…? — «а вдруг…?», «а что если…?». Чаще всего так озвучивают тревожный сценарий, но той же фразой можно и предложить идею: What if we try another hotel? После What if о реальном будущем ставят настоящее время, а не will.",
   "What if…?는 '~하면 어떡해?', '~하면 어쩌지?' 하고 걱정되는 상황을 상상할 때 씁니다. 같은 표현으로 '~하면 어때?' 하고 아이디어를 제안할 수도 있어요. 앞으로의 일이라도 뒤에는 will 대신 현재형을 씁니다."),
 "work": [
  E("What if the distributor asks for a bigger discount?","А вдруг дистрибьютор попросит скидку побольше?","대리점에서 할인을 더 해 달라고 하면 어떡하죠?"),
  E("What if the detector arrives damaged?","А что если детектор придёт повреждённым?","디텍터가 파손돼서 오면 어떡해요?"),
  E("What if the certificate expires before the tender?","А вдруг срок удостоверения истечёт до тендера?","입찰 전에 등록증이 만료되면 어떡하죠?"),
  E("What if we offer free user training?","А что если предложить бесплатное обучение персонала?","사용자 교육을 무료로 해 주면 어떨까요?"),
 ],
 "life": [
  E("What if we order pizza tonight?","А может, закажем сегодня пиццу?","오늘 저녁에 피자 시켜 먹을까?"),
  E("What if it rains on Saturday?","А вдруг в субботу будет дождь?","토요일에 비 오면 어떡해?"),
  E("What if I miss the last train?","А вдруг я опоздаю на последний поезд?","막차 놓치면 어떡하지?"),
  E("What if the kids don't like the new school?","А вдруг детям не понравится новая школа?","애들이 새 학교를 싫어하면 어떡하지?"),
 ],
 "dialogue": [
  D("A","Are you nervous about the trip?","Волнуешься перед поездкой?","출장 긴장돼요?"),
  D("B","A little. What if my visa doesn't come in time?","Немного. А если виза не придёт вовремя?","조금요. 비자가 제때 안 나오면 어떡해요?"),
  D("A","It'll be fine. You applied early.","Всё будет нормально. Ты же подавал заранее.","괜찮을 거예요. 일찍 신청했잖아요."),
  D("B","I know, but what if they ask for more documents?","Знаю, но а вдруг попросят ещё документы?","알죠, 근데 서류를 더 내라고 하면 어떡해요?", True),
 ],
 "notes": [
  N("Два значения: тревога (What if I miss the bus?) и предложение (What if we order pizza?). Различаются контекстом и интонацией.",
    "걱정(What if I miss the bus?)과 제안(What if we order pizza?) 두 가지로 쓰여요. 상황과 억양으로 구별합니다."),
  N("Время: о реальном — настоящее (What if it rains?), о маловероятном или для мягкого предложения — прошедшее (What if we left earlier?). What if it will rain ✗.",
    "현실적인 일은 현재형(What if it rains?), 가정이나 부드러운 제안은 과거형(What if we left earlier?)을 써요. What if it will rain은 틀립니다."),
  N("What if… vs How about…: после How about — существительное или -ing (How about Monday?), после What if — целое предложение (What if we meet on Monday?).",
    "How about 뒤에는 명사나 -ing가 오고(How about Monday?), What if 뒤에는 완전한 문장이 와요(What if we meet on Monday?)."),
 ],
 "quiz": [
  BUILD("А если он не возьмёт трубку?","그 사람이 전화 안 받으면 어떡해?","What if he doesn't answer the phone?",["will","when","answers"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "What if it rains tomorrow?","What if it will rain tomorrow?",
       "После What if о будущем используется настоящее время, will не нужен.",
       "What if 뒤에는 미래 일이라도 현재형을 쓰고 will은 넣지 않아요."),
 ],
}

L[27] = {
 "key": ["wrong", "right"],
 "meaning": N("Русское «не тот / неправильно» и корейское «잘못» по-английски часто передаются словами wrong и right. the wrong + существительное — «не тот» (the wrong bus, the wrong number), а глагол + wrong/right в конце — «неправильно/правильно» (I spelled it wrong, Did I say it right?). Типичная ошибка — пытаться перевести «잘못 탔다» глаголом вместо the wrong bus.",
   "'잘못 ~했다', '맞게 ~했다'를 영어로 할 때는 wrong과 right를 활용합니다. 대상을 잘못 고른 경우는 the wrong + 명사(the wrong bus, the wrong number), 방법이 틀리거나 맞은 경우는 동사 뒤에 wrong/right를 붙여요(I spelled it wrong, Did I say it right?). '버스를 잘못 탔다'를 동사로 옮기려다 어색해지는 경우가 많아요."),
 "work": [
  E("I think I sent the wrong quotation to Lima.","Кажется, я отправил в Лиму не то коммерческое предложение.","리마에 견적서를 잘못 보낸 것 같아요."),
  E("The invoice has the wrong serial number on it.","В инвойсе указан не тот серийный номер.","인보이스에 시리얼 번호가 잘못 들어가 있어요."),
  E("Did I pronounce the hospital's name right?","Я правильно произнёс название больницы?","제가 병원 이름을 맞게 발음했나요?"),
  E("We need to get the HS code right this time.","На этот раз надо правильно указать код ТН ВЭД.","이번엔 HS 코드를 제대로 써야 해요."),
 ],
 "life": [
  E("I took the wrong exit and got lost.","Я свернул не на тот съезд и заблудился.","출구를 잘못 나가서 길을 잃었어."),
  E("Oops, I bought the wrong kind of milk.","Ой, я купил не то молоко.","아, 우유를 잘못 샀네."),
  E("Did I set the alarm right?","Я правильно поставил будильник?","알람 제대로 맞췄나?"),
  E("My daughter got all her math problems right.","Дочка правильно решила все задачи по математике.","딸이 수학 문제를 다 맞혔어요."),
 ],
 "dialogue": [
  D("A","Excuse me, is this seat 14C?","Простите, это место 14C?","실례지만 여기 14C인가요?"),
  D("B","No, this is 15C. I think you're in the wrong row.","Нет, это 15C. По-моему, вы не в том ряду.","아니요, 여기는 15C예요. 줄을 잘못 찾으신 것 같아요."),
  D("A","Oh, sorry! Is 14 the row in front?","Ой, простите! 14-й — это ряд впереди?","어머, 죄송해요! 14열은 앞줄인가요?"),
  D("B","Yes, you got it right. It's one row up.","Да, всё верно. На ряд впереди.","네, 맞아요. 바로 한 줄 앞이에요.", True),
 ],
 "notes": [
  N("«Не тот» = the wrong + существительное: I took the wrong train, I called the wrong person. Не I took the train wrong и не mistake train.",
    "'엉뚱한 것을 골랐다'는 the wrong + 명사로 말해요. I took the wrong train이 맞고, I took the train wrong이나 mistake train은 어색합니다."),
  N("Наречия wrong/right ставятся в конец: I wrote it wrong, You did it right. В официальной речи — incorrectly/correctly; wrongly в разговоре почти не звучит.",
    "부사 wrong/right는 문장 끝에 둡니다. 격식 있는 글에서는 incorrectly/correctly를 쓰고, wrongly는 회화에서 거의 안 써요."),
  N("Полезные связки: get it right / get it wrong — «понять/сделать правильно или неправильно»: I hope I get it right this time. А Something's wrong with… — «что-то не так с…», это другое значение.",
    "get it right / get it wrong(제대로 하다/잘못 알다)도 많이 써요. Something's wrong with…는 '~에 문제가 있다'라는 다른 의미입니다."),
 ],
 "quiz": [
  BUILD("Кажется, я вышел не на той станции.","역을 잘못 내린 것 같아요.","I think I got off at the wrong station.",["mistake","in","wrongly"]),
  PICK("«Я сел не на тот поезд» — как сказать?","'기차를 잘못 탔어요'는?",
       "I took the wrong train.","I took the train wrong.",
       "«Не тот» передаётся через the wrong + существительное.",
       "대상을 잘못 고른 경우는 the wrong + 명사로 말해요."),
 ],
}

L[28] = {
 "key": ["should've", "shouldn't have", "should have"],
 "meaning": N("I should've + p.p. — «надо было…», I shouldn't have + p.p. — «не надо было…». Это сожаление о прошлом: вы сделали не так, как стоило. После should've всегда третья форма глагола (gone, eaten, said), а в речи это звучит как «шуда» и «шуднта».",
   "I should've + p.p.는 '~할걸', I shouldn't have + p.p.는 '~하지 말걸'이라는 후회 표현입니다. 이미 지나간 일을 두고 다르게 했어야 했다고 아쉬워할 때 써요. should've 뒤에는 반드시 과거분사(gone, eaten, said)가 오고, 발음은 '슈럽', '슈든트브'처럼 약하게 들립니다."),
 "work": [
  E("I should've checked the voltage before shipping.","Надо было проверить напряжение перед отправкой.","선적 전에 전압을 확인할걸."),
  E("We shouldn't have promised delivery in two weeks.","Не надо было обещать поставку за две недели.","2주 안에 납품하겠다고 약속하지 말걸."),
  E("I should've booked an earlier flight to São Paulo.","Надо было брать более ранний рейс в Сан-Паулу.","상파울루 가는 비행기를 더 이른 걸로 예약할걸."),
  E("I shouldn't have given them such a big discount.","Не надо было давать им такую большую скидку.","그렇게 큰 할인을 해 주지 말걸."),
 ],
 "life": [
  E("I should've brought an umbrella.","Надо было взять зонт.","우산 챙길걸."),
  E("I shouldn't have had that third coffee.","Не надо было пить третью чашку кофе.","커피 세 잔째는 마시지 말걸."),
  E("I should've gone to bed earlier.","Надо было лечь спать пораньше.","더 일찍 잘걸."),
  E("We should've left the house ten minutes earlier.","Надо было выйти из дома на десять минут раньше.","집에서 10분만 더 일찍 나올걸."),
 ],
 "dialogue": [
  D("A","You look exhausted.","Выглядишь вымотанным.","엄청 피곤해 보여요."),
  D("B","I am. I shouldn't have gone out last night.","Так и есть. Не надо было вчера никуда ходить.","맞아요. 어젯밤에 나가지 말걸."),
  D("A","Big meeting today, right?","Сегодня же важная встреча?","오늘 중요한 미팅 있잖아요?"),
  D("B","Yeah. I should've stayed home and slept.","Ага. Надо было остаться дома и выспаться.","네. 집에서 잠이나 잘걸.", True),
 ],
 "notes": [
  N("После should've — третья форма: gone, eaten, seen, taken. Частая ошибка: I should've went / I should've ate.",
    "should've 뒤에는 과거분사를 써요. I should've went, I should've ate는 흔한 실수입니다."),
  N("На письме — should've или should have, но никогда should of: это просто ошибка на слух, потому что 've звучит как of.",
    "글로 쓸 때는 should've나 should have로 씁니다. 발음이 비슷해서 should of로 쓰는 경우가 있는데 틀린 표기예요."),
  N("You should've… о другом человеке звучит как упрёк. Мягче: You could've told me или It might've been better to… А had to + глагол — о том, что пришлось сделать на самом деле.",
    "You should've…를 남에게 쓰면 나무라는 느낌이 들어요. 부드럽게는 You could've told me 등을 씁니다. had to는 실제로 해야만 했던 일을 말해요."),
 ],
 "quiz": [
  BUILD("Надо было мне сохранить чек.","영수증을 챙겨 둘걸.","I should've kept the receipt.",["keep","of","must"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "I should've gone to bed earlier.","I should've went to bed earlier.",
       "После should've нужна третья форма глагола: gone, а не went.",
       "should've 뒤에는 과거분사 gone을 써야 해요. went는 과거형입니다."),
 ],
}

L[29] = {
 "key": ["next time"],
 "meaning": N("next time — «в следующий раз»: так обещают исправиться, откладывают встречу или дают совет на будущее. Можно сказать просто Next time, I'll… или сделать next time союзом: Next time you're in town, call me. В такой части предложения ставится настоящее время, а не will.",
   "next time은 '다음에', '다음에 ~하면'이라는 뜻으로 약속, 미루기, 조언에 두루 씁니다. Next time, I'll…처럼 부사로 쓰기도 하고, Next time you're in town, call me처럼 뒤에 문장을 붙일 수도 있어요. 이때 next time 뒤 문장은 미래라도 현재형을 씁니다."),
 "work": [
  E("Next time I'm in Almaty, let's visit the check-up center together.","Когда в следующий раз буду в Алматы, давай вместе съездим в чекап-центр.","다음에 알마티 가면 같이 검진센터에 가 봐요."),
  E("Next time, please send the quotation in dollars.","В следующий раз, пожалуйста, присылайте КП в долларах.","다음엔 견적을 달러로 보내 주세요."),
  E("Next time we ship to Lima, let's use a different forwarder.","В следующий раз, когда будем отправлять в Лиму, возьмём другого экспедитора.","다음에 리마로 보낼 땐 다른 포워더를 쓰죠."),
  E("We lost this tender, but next time we'll be ready.","Этот тендер мы проиграли, но в следующий раз будем готовы.","이번 입찰은 졌지만 다음엔 제대로 준비할 거예요."),
 ],
 "life": [
  E("Next time you're in Seoul, give me a call.","Будешь в следующий раз в Сеуле — звони.","다음에 서울 오면 연락해."),
  E("Next time, let's try that Thai place.","В следующий раз давай сходим в тот тайский ресторан.","다음엔 그 태국 음식점 가 보자."),
  E("Next time I go to Japan, I want to see Kyoto.","В следующий раз в Японии хочу посмотреть Киото.","다음에 일본 가면 교토에 가 보고 싶어."),
  E("Next time I'll put less salt in the pasta.","В следующий раз положу в пасту меньше соли.","다음엔 파스타에 소금을 덜 넣어야겠다."),
 ],
 "dialogue": [
  D("A","Are you free for dinner this Friday?","Свободен в пятницу на ужин?","이번 주 금요일에 저녁 시간 돼?"),
  D("B","Sorry, I'm flying to Moscow on Thursday.","Извини, в четверг лечу в Москву.","미안, 목요일에 모스크바 가."),
  D("A","Oh, okay. Next time, then.","А, ладно. Тогда в следующий раз.","아, 그래. 그럼 다음에 보자."),
  D("B","Definitely. Next time I'm back, dinner's on me.","Обязательно. Когда вернусь, ужин за мной.","꼭. 다음에 돌아오면 저녁은 내가 살게.", True),
 ],
 "notes": [
  N("В части с next time — настоящее время: Next time you come (не will come), let me know. Will остаётся во второй части: Next time I see him, I'll ask.",
    "next time 뒤 문장에는 will 없이 현재형을 씁니다(Next time you come). will은 뒤쪽 주절에만 넣어요."),
  N("Русскоязычные часто добавляют предлог: in next time / at next time ✗. Правильно просто next time. То же с last time: Last time I was here, it rained.",
    "next time 앞에 in이나 at을 붙이지 않아요. last time(지난번)도 마찬가지로 전치사 없이 씁니다."),
  N("Готовые фразы: Maybe next time — вежливый отказ, Better luck next time — «в следующий раз повезёт», Can I take a rain check? — «давай перенесём».",
    "Maybe next time(다음에요, 정중한 거절), Better luck next time(다음엔 잘될 거야), Can I take a rain check?(다음으로 미뤄도 될까요?)도 같이 알아 두세요."),
 ],
 "quiz": [
  BUILD("В следующий раз приходи пораньше.","다음엔 좀 일찍 와.","Come a little earlier next time.",["in","will","last"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Next time you visit, let me know.","Next time you will visit, let me know.",
       "В части с next time будущее передаётся настоящим временем: you visit.",
       "next time 뒤 문장은 미래라도 현재형 you visit을 써요."),
 ],
}

L[30] = {
 "key": ["looks like", "look like", "looked like"],
 "meaning": N("It looks like + предложение — вывод по тому, что вы видите: «похоже, будет дождь», «кажется, они закрыты». В разговоре It часто опускают: Looks like we're early. Важно: перед прилагательным like не нужен — It looks expensive, а не It looks like expensive.",
   "It looks like + 문장은 눈앞에 보이는 상황을 보고 '~하려나 보네', '~인가 보네'라고 짐작할 때 씁니다. 회화에서는 It을 빼고 Looks like…라고도 많이 해요. 형용사만 올 때는 like 없이 It looks expensive라고 해야 합니다."),
 "work": [
  E("It looks like the distributor is talking to our competitor.","Похоже, дистрибьютор ведёт переговоры с нашим конкурентом.","대리점이 경쟁사랑 얘기하고 있나 보네요."),
  E("Looks like the shipment is stuck in customs again.","Похоже, груз опять застрял на таможне.","화물이 또 세관에 묶여 있나 보네요."),
  E("It looks like the hospital wants the mobile X-ray too.","Похоже, больница хочет ещё и передвижной рентген.","병원에서 이동형 X-ray도 원하나 보네요."),
  E("It looks like the tender was postponed until March.","Похоже, тендер перенесли на март.","입찰이 3월로 연기됐나 보네요."),
 ],
 "life": [
  E("It looks like it's going to rain.","Похоже, будет дождь.","비가 오려나 보네."),
  E("Looks like we're out of milk.","Похоже, молоко закончилось.","우유 다 떨어졌나 보네."),
  E("It looks like the kids already ate.","Похоже, дети уже поели.","애들은 벌써 먹었나 보네."),
  E("Looks like the gym is closed today.","Похоже, спортзал сегодня закрыт.","헬스장 오늘 문 닫았나 보네."),
 ],
 "dialogue": [
  D("A","Wow, the line at check-in is huge.","Ого, какая очередь на регистрацию.","와, 체크인 줄 엄청 기네요."),
  D("B","Yeah, it looks like two flights are checking in at once.","Да, похоже, регистрируют сразу два рейса.","네, 비행기 두 편이 한꺼번에 체크인하나 봐요."),
  D("A","Should we use the kiosk instead?","Может, через киоск?","대신 키오스크 쓸까요?"),
  D("B","Good idea. It looks like there's no line there.","Хорошая мысль. Похоже, там очереди нет.","좋아요. 거긴 줄이 없나 보네요.", True),
 ],
 "notes": [
  N("It looks like + предложение или существительное (It looks like a hotel), но It looks + прилагательное (It looks new). It looks like new ✗.",
    "looks like 뒤에는 문장이나 명사가 오고(It looks like a hotel), 형용사는 like 없이 써요(It looks new)."),
  N("Looks like… без It — непринуждённый вариант. It seems like… близко по смыслу, но опирается не только на то, что видно, а на общее впечатление или услышанное.",
    "It을 빼고 Looks like…라고 하면 더 캐주얼해요. It seems like…는 눈에 보이는 것뿐 아니라 들은 정보나 전체적인 인상으로 판단할 때 씁니다."),
  N("На работе It looks like… — мягкий способ указать на проблему, не обвиняя: It looks like there's a mistake in the invoice.",
    "업무에서 It looks like…는 문제를 부드럽게 지적할 때 좋아요. It looks like there's a mistake in the invoice처럼 상대를 탓하지 않는 느낌이 납니다."),
 ],
 "quiz": [
  BUILD("Похоже, он сегодня не придёт.","그 사람 오늘 안 오려나 보네.","It looks like he's not coming today.",["seems","will","look"]),
  PICK("«Выглядит дорого» — что правильно?","'비싸 보여요'는?",
       "It looks expensive.","It looks like expensive.",
       "Перед прилагательным like не нужен; looks like ставится перед предложением или существительным.",
       "형용사 앞에는 like를 쓰지 않아요. looks like 뒤에는 문장이나 명사가 옵니다."),
 ],
}

L[31] = {
 "key": ["look how"],
 "meaning": N("Look how… — «посмотри, как/какой…»: обращаем внимание собеседника на что-то впечатляющее или удивительное. Структура: Look how + прилагательное/наречие + подлежащее + глагол — с прямым порядком слов. Часто используется с переменами: Look how big she's gotten!",
   "Look how…는 '~한 것 좀 봐'라고 놀랍거나 인상적인 것을 상대에게 가리킬 때 씁니다. Look how + 형용사/부사 + 주어 + 동사 순서로, 의문문 어순을 쓰지 않아요. Look how big she's gotten!처럼 변화를 보고 감탄할 때 특히 자주 씁니다."),
 "work": [
  E("Look how clear this image is!","Посмотрите, какое чёткое изображение!","이 영상 선명한 것 좀 보세요!"),
  E("Look how much our sales in Brazil have grown!","Посмотрите, как выросли наши продажи в Бразилии!","브라질 매출 이렇게 늘어난 것 좀 보세요!"),
  E("Look how busy our booth is today!","Смотри, сколько народу сегодня у нашего стенда!","오늘 우리 부스 붐비는 것 좀 봐요!"),
  E("Look how many patients came in this morning!","Смотрите, сколько пациентов пришло сегодня утром!","오늘 아침에 환자 이렇게 많이 온 것 좀 보세요!"),
 ],
 "life": [
  E("Look how tall my son has gotten!","Смотри, как вытянулся мой сын!","우리 아들 키 큰 것 좀 봐!"),
  E("Look how beautiful the sunset is.","Посмотри, какой красивый закат.","노을 예쁜 것 좀 봐."),
  E("Look how fast the dog is running!","Смотри, как быстро бежит собака!","강아지 빨리 뛰는 것 좀 봐!"),
  E("Look how long the line is at the café.","Смотри, какая очередь в кафе.","카페 줄 긴 것 좀 봐."),
 ],
 "dialogue": [
  D("A","Here are some photos from our trip to Jeju.","Вот фотки с нашей поездки на Чеджу.","제주도 여행 사진이에요."),
  D("B","Wow, look how blue the water is!","Ух ты, посмотри, какая синяя вода!","와, 바다 파란 것 좀 봐요!"),
  D("A","And this is my daughter on the beach.","А это моя дочка на пляже.","그리고 이건 해변에 있는 우리 딸이에요."),
  D("B","Look how much she's grown!","Посмотри, как она выросла!","딸 많이 큰 것 좀 봐요!", True),
 ],
 "notes": [
  N("Порядок слов прямой: Look how big it is, а не Look how big is it. Это не вопрос, а восклицание.",
    "의문문이 아니라 감탄이므로 Look how big it is처럼 평서문 어순을 씁니다. Look how big is it은 틀려요."),
  N("Look at how… — то же самое, чуть длиннее. А Look what you did! — «посмотри, что ты наделал», с упрёком. Look how… тоже бывает ироничным: Look how early you are! (опоздавшему).",
    "Look at how…도 같은 뜻이에요. Look what you did!는 '네가 한 짓 좀 봐'라는 핀잔입니다. Look how…도 Look how early you are!처럼 비꼬는 말로 쓸 수 있어요."),
  N("Похожие варианты: See how…? — «видишь, как…?», Can you believe how…? — «представляешь, насколько…?». С переменами удобно сочетать с gotten/grown.",
    "비슷하게 See how…?(~한 거 보이지?), Can you believe how…?(~한 게 믿겨져?)도 씁니다. 변화를 말할 때는 gotten, grown과 잘 어울려요."),
 ],
 "quiz": [
  BUILD("Посмотри, какое сегодня красивое небо.","오늘 하늘 예쁜 것 좀 봐.","Look how beautiful the sky is today.",["what","does","so"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Look how tall he is!","Look how tall is he!",
       "Это восклицание, а не вопрос, поэтому порядок слов прямой: he is.",
       "감탄문이므로 평서문 어순 he is를 써요."),
 ],
}

L[32] = {
 "key": ["gotten"],
 "meaning": N("It's gotten + сравнительная степень — «стало (более)…»: вы замечаете перемену по сравнению с прошлым. It's = it has, gotten — американская третья форма от get. В британском варианте говорят got: It's got colder.",
   "It's gotten + 비교급은 예전과 비교해서 '~해졌네'라고 변화를 알아챘을 때 씁니다. It's는 it has의 줄임말이고 gotten은 get의 미국식 과거분사예요. 영국식으로는 It's got colder처럼 got을 씁니다."),
 "work": [
  E("Shipping to Brazil has gotten a lot more expensive.","Доставка в Бразилию сильно подорожала.","브라질 운송비가 훨씬 비싸졌어요."),
  E("The competition in Kazakhstan has gotten much tougher.","Конкуренция в Казахстане стала намного жёстче.","카자흐스탄 경쟁이 훨씬 치열해졌어요."),
  E("Our detectors have gotten lighter and cheaper.","Наши детекторы стали легче и дешевле.","우리 디텍터가 더 가볍고 저렴해졌어요."),
  E("Customs in Uzbekistan has gotten faster lately.","В последнее время таможня в Узбекистане стала работать быстрее.","요즘 우즈베키스탄 통관이 빨라졌어요."),
 ],
 "life": [
  E("It's gotten so much colder this week.","На этой неделе так похолодало.","이번 주에 엄청 추워졌네."),
  E("My daughter's gotten really good at piano.","Дочка стала очень хорошо играть на пианино.","딸이 피아노 실력이 정말 많이 늘었어요."),
  E("Traffic has gotten worse since they closed the bridge.","С тех пор как закрыли мост, пробки стали хуже.","다리를 막은 뒤로 차가 더 막혀요."),
  E("The gym's gotten more crowded since January.","С января в спортзале стало больше народу.","1월부터 헬스장에 사람이 더 많아졌어요."),
 ],
 "dialogue": [
  D("A","Have you been to this café before?","Ты был в этом кафе раньше?","이 카페 와 본 적 있어요?"),
  D("B","Yeah, a few years ago. It's gotten a lot busier.","Да, пару лет назад. Народу стало намного больше.","네, 몇 년 전에요. 손님이 훨씬 많아졌네요."),
  D("A","And the prices have gone up, too.","И цены тоже выросли.","가격도 올랐어요."),
  D("B","True. The coffee's gotten more expensive.","Точно. Кофе подорожал.","맞아요. 커피가 비싸졌네요.", True),
 ],
 "notes": [
  N("gotten — американская форма, got — британская. Осторожно: британское It's got… может значить и «у него есть» (It's got four wheels).",
    "gotten은 미국식, got은 영국식이에요. 영국식 It's got…은 '~을 가지고 있다'라는 뜻일 수도 있으니 문맥을 보세요."),
  N("It's gotten colder — результат: сейчас холоднее, чем было. It's getting colder — процесс идёт прямо сейчас: «становится холоднее». It's getting late — «уже поздновато».",
    "It's gotten colder는 '추워졌다'는 결과, It's getting colder는 '점점 추워지고 있다'는 진행 중인 변화예요. It's getting late(시간이 늦어지네)도 자주 씁니다."),
  N("Усилители: a lot, much, so, way — It's gotten way better. Не удваивайте сравнение: more bigger ✗, more better ✗.",
    "a lot, much, so, way로 강조할 수 있어요(It's gotten way better). more bigger, more better처럼 비교급을 겹쳐 쓰지 마세요."),
 ],
 "quiz": [
  BUILD("Здесь стало намного тише.","여기 훨씬 조용해졌네.","It's gotten much quieter here.",["more","quiet","getting"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "It's gotten much better.","It's gotten more better.",
       "better уже сравнительная степень, more не нужен. Усилить можно словом much.",
       "better가 이미 비교급이라 more를 붙이지 않아요. 강조할 때는 much를 씁니다."),
 ],
}

L[33] = {
 "key": ["can't tell", "couldn't tell", "can you tell"],
 "meaning": N("I can't tell if… — «не могу понять / не разберу, … ли»: информация перед вами, но определить невозможно. Здесь tell значит «различить, понять по признакам», а не «рассказать». После if/whether — прямой порядок слов, часто с or: if it's A or B.",
   "I can't tell if…는 눈앞에 보이거나 들리는데도 '~인지 모르겠네', '~인지 구별이 안 되네'라고 할 때 씁니다. 여기서 tell은 '말하다'가 아니라 '알아보다, 구별하다'라는 뜻이에요. if/whether 뒤에는 평서문 어순을 쓰고, or로 두 가지를 비교하기도 합니다."),
 "work": [
  E("I can't tell if the distributor is happy with our offer.","Не могу понять, доволен ли дистрибьютор нашим предложением.","대리점이 우리 제안에 만족하는지 모르겠네요."),
  E("I can't tell if this damage happened during shipping.","Не разберу, появилось ли это повреждение при перевозке.","이 파손이 운송 중에 생긴 건지 모르겠네요."),
  E("From this photo, I can't tell if it's the old model or the new one.","По этой фотографии не понять, старая это модель или новая.","이 사진으론 구형인지 신형인지 모르겠어요."),
  E("Can you tell if the image is any sharper now?","Можешь понять, стало ли изображение чётче?","영상이 좀 더 선명해졌는지 보여요?"),
 ],
 "life": [
  E("I can't tell if the milk is still good.","Не пойму, молоко ещё не испортилось?","우유가 아직 괜찮은 건지 모르겠네."),
  E("I can't tell if my son is sick or just tired.","Не пойму, сын заболел или просто устал.","아들이 아픈 건지 그냥 피곤한 건지 모르겠어."),
  E("I couldn't tell if it was raining or not.","Я не мог понять, идёт дождь или нет.","비가 오는 건지 안 오는 건지 모르겠더라."),
  E("I can't tell if this jacket is black or navy.","Не пойму, эта куртка чёрная или тёмно-синяя.","이 재킷이 검정인지 남색인지 모르겠네."),
 ],
 "dialogue": [
  D("A","How did the meeting with the hospital go?","Как прошла встреча с больницей?","병원 미팅 어땠어요?"),
  D("B","Hard to say. I can't tell if they're serious.","Трудно сказать. Не пойму, серьёзно ли они настроены.","글쎄요. 진지하게 생각하는 건지 모르겠어요."),
  D("A","Did they ask about delivery times?","Про сроки поставки спрашивали?","납기 물어봤어요?"),
  D("B","Yes, but I can't tell if that's a good sign.","Да, но не пойму, хороший ли это знак.","네, 근데 그게 좋은 신호인지 모르겠어요.", True),
 ],
 "notes": [
  N("I don't know if… — не хватает информации; I can't tell if… — всё перед глазами, но не получается определить. Сравните: I don't know if he's married ↔ I can't tell if he's joking.",
    "I don't know if…는 정보가 없어서 모르는 것이고, I can't tell if…는 보고 들어도 판단이 안 되는 거예요."),
  N("После if/whether — прямой порядок слов: I can't tell if she's serious, не if is she serious. Для двух вариантов добавьте or: if it's new or used.",
    "if/whether 뒤는 평서문 어순이에요. 두 가지 중에 고민될 때는 or를 붙입니다(if it's new or used)."),
  N("Полезные варианты: Hard to tell — короткий ответ «трудно сказать»; You can't even tell — «даже незаметно»: You can't even tell it was repaired.",
    "Hard to tell(잘 모르겠어요)은 짧은 대답으로, You can't even tell(티도 안 나요)은 칭찬으로 자주 써요."),
 ],
 "quiz": [
  BUILD("Не пойму, он спит или нет.","그 사람 자는 건지 모르겠네.","I can't tell if he's sleeping.",["say","is","know"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "I can't tell if she's serious.","I can't tell if is she serious.",
       "После if — прямой порядок слов: she's, а не is she.",
       "if 뒤에는 평서문 어순 she's를 써요."),
 ],
}

L[34] = {
 "key": ["needs to be", "need to be"],
 "meaning": N("It needs to be + сравнительная степень — «надо, чтобы было (более)…»: так говорят, что нужно улучшить или поправить. Удобно для замечаний по еде, документам, продукту. Длинные прилагательные идут с more: more detailed, more competitive.",
   "It needs to be + 비교급은 '더 ~해야 돼'라고 개선이 필요한 점을 말할 때 씁니다. 음식, 서류, 제품에 대한 의견을 낼 때 유용해요. 긴 형용사는 more를 붙여 more detailed, more competitive처럼 말합니다."),
 "work": [
  E("The quotation needs to be more detailed.","Коммерческое предложение нужно сделать подробнее.","견적서가 더 자세해야 돼요."),
  E("Our price needs to be lower to win this tender.","Чтобы выиграть этот тендер, цена должна быть ниже.","이 입찰을 따려면 가격이 더 낮아야 돼요."),
  E("The training needs to be shorter for the hospital staff.","Обучение для персонала больницы нужно сделать короче.","병원 직원 교육은 더 짧아야 돼요."),
  E("The report for the executives needs to be clearer.","Отчёт для руководства должен быть понятнее.","임원 보고서는 더 명확해야 돼요."),
 ],
 "life": [
  E("The soup needs to be a little saltier.","Суп надо бы чуть посолить.","국에 간을 좀 더 해야겠어."),
  E("My new password needs to be longer.","Новый пароль должен быть длиннее.","새 비밀번호가 더 길어야 된대."),
  E("The music needs to be quieter. The baby's sleeping.","Музыку надо сделать потише, малыш спит.","음악 좀 더 작게 해야 돼. 아기 자."),
  E("The kids' bedtime needs to be earlier on school nights.","В будни детям надо ложиться пораньше.","학교 가는 날엔 애들이 더 일찍 자야 돼."),
 ],
 "dialogue": [
  D("A","What do you think of the new brochure?","Как тебе новая брошюра?","새 브로슈어 어때요?"),
  D("B","It's nice, but the text needs to be shorter.","Хорошая, но текст надо сократить.","괜찮은데 글이 더 짧아야 돼요."),
  D("A","What about the photos?","А фотографии?","사진은요?"),
  D("B","They need to be bigger and clearer.","Их нужно сделать крупнее и чётче.","사진은 더 크고 선명해야 돼요.", True),
 ],
 "notes": [
  N("Короткие прилагательные — с -er (bigger, cheaper), длинные — с more (more detailed). Не смешивайте: more bigger ✗, more cheaper ✗.",
    "짧은 형용사는 -er(bigger, cheaper), 긴 형용사는 more(more detailed)를 써요. more bigger처럼 겹쳐 쓰면 틀립니다."),
  N("Другие варианты: needs to be + p.p. — «нужно сделать что-то с ним» (It needs to be fixed), It needs more salt — «не хватает соли». It should be… — мягче, It has to be… — строже.",
    "needs to be + p.p.는 '~되어야 한다'(It needs to be fixed), It needs more salt는 '소금이 더 필요해'예요. It should be…는 더 부드럽고, It has to be…는 더 단호합니다."),
  N("С клиентами смягчайте: It might need to be a bit shorter, Maybe it needs to be a little clearer. Слова a bit / a little сильно снижают категоричность.",
    "고객에게는 It might need to be a bit shorter처럼 부드럽게 말하는 게 좋아요. a bit, a little만 넣어도 훨씬 덜 단호하게 들립니다."),
 ],
 "quiz": [
  BUILD("Пароль должен быть длиннее.","비밀번호가 더 길어야 돼요.","The password needs to be longer.",["more","long","need"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "It needs to be cheaper.","It needs to be more cheaper.",
       "cheaper уже сравнительная степень, more лишнее.",
       "cheaper가 이미 비교급이라 more를 붙이지 않아요."),
 ],
}

L[35] = {
 "key": ["too many", "too much"],
 "meaning": N("There are too many… — «слишком много…» с неодобрением: больше, чем нужно или удобно. too many — с исчисляемыми во множественном числе (people, cars), too much — с неисчисляемыми (traffic, work, sugar). Внимание: корейское «너무» и русское «очень» часто означают просто «очень», а too — это всегда перебор.",
   "There are too many…는 '~가 너무 많아'라고 필요 이상으로 많아서 불편하거나 싫을 때 씁니다. 셀 수 있는 복수 명사에는 too many(people, cars), 셀 수 없는 명사에는 too much(traffic, work, sugar)를 써요. 한국어 '너무'는 '정말'이라는 좋은 뜻으로도 쓰지만, 영어 too는 항상 지나치다는 부정적인 느낌입니다."),
 "work": [
  E("There are too many dealers selling our X-ray in Mexico.","В Мексике слишком много дилеров продают наш рентген.","멕시코에서 우리 X-ray를 파는 딜러가 너무 많아요."),
  E("There's too much paperwork for this tender.","Для этого тендера слишком много бумажной работы.","이번 입찰은 서류 작업이 너무 많아요."),
  E("There are too many service complaints from Peru this month.","В этом месяце из Перу слишком много сервисных жалоб.","이번 달에 페루에서 서비스 불만이 너무 많이 들어와요."),
  E("There are too many meetings on my calendar this week.","На этой неделе у меня в календаре слишком много встреч.","이번 주 일정에 회의가 너무 많아요."),
 ],
 "life": [
  E("There are too many tourists here in the summer.","Летом здесь слишком много туристов.","여름엔 여기 관광객이 너무 많아."),
  E("There's too much sugar in this cake.","В этом торте слишком много сахара.","이 케이크 설탕이 너무 많이 들어갔어."),
  E("There are too many toys in the living room.","В гостиной слишком много игрушек.","거실에 장난감이 너무 많아."),
  E("There aren't too many people at the gym this morning.","Сегодня утром в зале не так уж много народу.","오늘 아침엔 헬스장에 사람이 별로 없네."),
 ],
 "dialogue": [
  D("A","Why don't we eat here?","Может, поедим здесь?","여기서 먹을까요?"),
  D("B","Hmm, there are too many people waiting.","Хм, тут слишком много людей ждёт.","음, 기다리는 사람이 너무 많아요."),
  D("A","How about the place across the street?","А то место через дорогу?","길 건너 그 집은요?"),
  D("B","Sure. There aren't too many people there.","Давай. Там народу не так много.","좋아요. 거긴 사람이 별로 없네요.", True),
 ],
 "notes": [
  N("too many + множественное число (people, emails), too much + неисчисляемое (work, traffic, noise). Ошибка: too many traffics — traffic не бывает во множественном числе.",
    "too many 뒤에는 복수 명사, too much 뒤에는 셀 수 없는 명사가 와요. traffic은 셀 수 없어서 too many traffics라고 하지 않습니다."),
  N("too — всегда «чересчур». Если хотите похвалить, используйте so/really: There are so many good restaurants here. Фраза There are too many good restaurants прозвучит как жалоба.",
    "too는 항상 '지나치게'라는 뜻이에요. 좋은 의미로 '정말 많다'고 할 때는 so나 really를 써서 There are so many good restaurants here라고 합니다."),
  N("not too many / not too much — «не так уж много», мягкий способ сказать «мало»: There weren't too many people. Ещё полезно: way too many — «слишком уж много».",
    "not too many / not too much는 '그렇게 많지 않다'는 부드러운 표현이에요. way too many는 '너무너무 많다'고 강조할 때 씁니다."),
 ],
 "quiz": [
  BUILD("В этом городе слишком много туристов.","이 도시는 관광객이 너무 많아요.","There are too many tourists in this city.",["much","is","very"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "There's too much traffic today.","There are too many traffics today.",
       "traffic — неисчисляемое существительное, поэтому too much и единственное число.",
       "traffic은 셀 수 없는 명사라서 too much와 단수형을 씁니다."),
 ],
}

L[36] = {
 "key": ["keep", "kept"],
 "meaning": N("keep + -ing — «всё время, снова и снова, то и дело»: действие повторяется, и обычно это раздражает (My phone keeps freezing). В прошедшем — kept -ing. В положительном смысле keep -ing значит «продолжать»: Keep going!",
   "keep + -ing는 '자꾸 ~해', '계속 ~해'라고 같은 일이 반복될 때 씁니다. 대부분 짜증 나거나 곤란한 상황에 쓰여요(My phone keeps freezing). 과거는 kept -ing이고, Keep going!처럼 긍정적으로 '계속하다'라는 뜻으로도 씁니다."),
 "work": [
  E("The distributor keeps asking for a lower price.","Дистрибьютор всё время просит снизить цену.","대리점이 자꾸 가격을 낮춰 달라고 해요."),
  E("The detector keeps showing the same error code.","Детектор то и дело выдаёт одну и ту же ошибку.","디텍터에 자꾸 같은 에러 코드가 떠요."),
  E("Customs kept asking for new documents.","Таможня всё время запрашивала новые документы.","세관에서 자꾸 새 서류를 달라고 했어요."),
  E("Keep pushing. We're close to closing this deal.","Не сбавляйте темп, мы почти закрыли сделку.","계속 밀어붙여요. 계약 거의 다 됐어요."),
 ],
 "life": [
  E("My son keeps asking for a puppy.","Сын всё время просит щенка.","아들이 자꾸 강아지 사 달라고 해."),
  E("I keep forgetting my gym bag.","Я всё время забываю сумку для спортзала.","운동 가방을 자꾸 깜빡해."),
  E("The neighbor's dog kept barking all night.","Соседская собака всю ночь лаяла не переставая.","옆집 개가 밤새 계속 짖었어."),
  E("I keep waking up at 4 a.m. after my trips.","После командировок я всё время просыпаюсь в четыре утра.","출장 다녀오면 자꾸 새벽 4시에 깨."),
 ],
 "dialogue": [
  D("A","Is everything okay with your laptop?","С ноутбуком всё в порядке?","노트북 괜찮아요?"),
  D("B","Not really. It keeps shutting down.","Не совсем. Он всё время выключается.","아니요. 자꾸 꺼져요."),
  D("A","Maybe it's overheating.","Может, перегревается.","과열됐나 봐요."),
  D("B","Maybe. And the Wi-Fi keeps disconnecting, too.","Может быть. И вайфай постоянно отваливается.","그런가 봐요. 와이파이도 자꾸 끊겨요.", True),
 ],
 "notes": [
  N("После keep — только -ing: keep calling, не keep to call и не keep call. keep on -ing — то же, но с ещё большим раздражением.",
    "keep 뒤에는 반드시 -ing를 써요. keep to call, keep call은 틀립니다. keep on -ing는 짜증이 더 강하게 느껴져요."),
  N("Положительное значение — «продолжать»: Keep trying! Keep up the good work! Так подбадривают коллег и детей.",
    "Keep trying!, Keep up the good work!처럼 '계속 열심히 해'라고 격려할 때도 keep을 씁니다."),
  N("Похожее раздражение передаёт always + Continuous: He's always complaining. Разница: keep -ing — повтор в конкретный период, always -ing — вечная привычка человека.",
    "He's always complaining처럼 always + 진행형도 짜증을 나타내요. keep -ing는 특정 시기에 반복되는 일, always -ing는 늘 그러는 습관에 가깝습니다."),
 ],
 "quiz": [
  BUILD("Я постоянно теряю ключи.","자꾸 열쇠를 잃어버려요.","I keep losing my keys.",["to","lose","always"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "He keeps interrupting me.","He keeps to interrupt me.",
       "После keep нужна форма -ing, частица to не используется.",
       "keep 뒤에는 to부정사가 아니라 -ing를 써요."),
 ],
}

L[37] = {
 "key": ["It's"],
 "meaning": N("It's + -ing — так по-английски описывают ощущение, которое есть прямо сейчас: It's itching — чешется, It's stinging — щиплет, It's burning — жжёт. Тот же приём для погоды: It's freezing — дубак, It's boiling — пекло. Можно назвать часть тела: My back is killing me.",
   "It's + -ing는 지금 느껴지는 감각을 '(느낌이) ~하네'라고 생생하게 표현할 때 씁니다. It's itching(가렵네), It's stinging(따갑네), It's burning(화끈거리네)처럼요. 날씨에도 It's freezing(얼어 죽겠네), It's boiling(푹푹 찌네)이라고 하고, 신체 부위를 주어로 My back is killing me처럼 말하기도 해요."),
 "work": [
  E("It's snowing hard in Almaty, so our flight's delayed.","В Алматы сильный снегопад, наш рейс задерживают.","알마티에 눈이 많이 와서 비행기가 지연됐어요."),
  E("It's boiling in Lima, and the hotel AC isn't working.","В Лиме пекло, а кондиционер в отеле не работает.","리마는 푹푹 찌는데 호텔 에어컨이 안 돼요."),
  E("It's pouring in São Paulo, so we'll be late to the hospital.","В Сан-Паулу ливень, так что в больницу мы опоздаем.","상파울루에 비가 쏟아져서 병원에 늦을 것 같아요."),
  E("My shoulder's stiff from the long flight. It's really aching.","Плечо затекло после долгого перелёта — так и ноет.","오래 비행기를 탔더니 어깨가 뻐근해요. 계속 쑤시네요."),
 ],
 "life": [
  E("It's itching like crazy. I think it's a mosquito bite.","Чешется ужасно — кажется, комар укусил.","엄청 가려워. 모기 물렸나 봐."),
  E("I burned my finger cooking. It's still stinging.","Обжёг палец, пока готовил. До сих пор щиплет.","요리하다 손가락을 데었어. 아직도 쓰라려."),
  E("It's freezing outside, kids. Wear your gloves.","Дети, на улице дубак, наденьте перчатки.","얘들아, 밖에 엄청 추워. 장갑 껴."),
  E("My foot fell asleep, and now it's tingling.","Я отсидел ногу, теперь покалывает.","발이 저려서 찌릿찌릿해."),
 ],
 "dialogue": [
  D("A","Are you okay? You keep rubbing your eyes.","Ты в порядке? Всё трёшь глаза.","괜찮아요? 자꾸 눈을 비비네요."),
  D("B","The air on the plane was so dry. My eyes are burning.","В самолёте был такой сухой воздух. Глаза жжёт.","기내 공기가 너무 건조했어요. 눈이 따가워요."),
  D("A","Do you want some eye drops?","Хочешь глазные капли?","안약 줄까요?"),
  D("B","Yes, please. It's really stinging.","Да, пожалуйста. Очень щиплет.","네, 주세요. 진짜 따갑네요.", True),
 ],
 "notes": [
  N("Ощущения «здесь и сейчас» удобно описывать в Continuous: It's itching, My head is pounding. Простое It itches тоже верно, но звучит как общее описание.",
    "지금 느끼는 감각은 진행형으로 말하면 생생해요(It's itching, My head is pounding). It itches도 맞지만 일반적인 설명처럼 들립니다."),
  N("Погода с «усилением»: freezing — гораздо сильнее, чем cold; boiling — сильнее, чем hot; pouring — ливень. It's freezing звучит естественнее, чем It's very cold.",
    "freezing은 cold보다, boiling은 hot보다 훨씬 강한 표현이에요. pouring은 비가 쏟아질 때 씁니다. It's very cold보다 It's freezing이 더 자연스러워요."),
  N("X is killing me — разговорное «болит/достаёт ужасно». У врача за границей пригодятся: It's burning, It's throbbing, It's tingling (покалывает), It's stinging.",
    "X is killing me는 '아파 죽겠다'는 구어체예요. 해외에서 병원에 갈 때 It's burning, It's throbbing, It's tingling(저려요), It's stinging을 알아 두면 좋습니다."),
 ],
 "quiz": [
  BUILD("Ноги просто отваливаются.","발 아파 죽겠어요.","My feet are killing me.",["is","kill","hurts"]),
  PICK("«Голова раскалывается» — что звучит естественно?","'머리 아파 죽겠어'는?",
       "My head is killing me.","My head kills me.",
       "Сильную боль прямо сейчас описывают в Continuous: is killing me.",
       "지금 느끼는 심한 통증은 진행형 is killing me로 말해요."),
 ],
}

L[38] = {
 "key": ["What should"],
 "meaning": N("What should I…? — «что мне…?», «что бы такого…?»: спрашиваете совета у других или размышляете вслух, что выбрать — надеть, заказать, подарить, сказать. После should — глагол без to, порядок слов вопросительный. Часто говорится самому себе, не требуя ответа.",
   "What should I…?는 '뭘 ~하지?', '뭘 ~해야 하지?'라고 무엇을 입을지, 시킬지, 살지, 말할지 고민할 때 씁니다. 다른 사람에게 조언을 구할 때도, 혼잣말로 고민할 때도 써요. should 뒤에는 to 없는 동사원형이 옵니다."),
 "work": [
  E("What should I tell the hospital about the delay?","Что мне сказать больнице о задержке?","병원에 지연 건을 뭐라고 말하지?"),
  E("What should we offer if they ask for a discount?","Что нам предложить, если попросят скидку?","할인해 달라고 하면 우리가 뭘 제시해야 하죠?"),
  E("What should I put in the report for the executives?","Что мне включить в отчёт для руководства?","임원 보고서에 뭘 넣어야 하지?"),
  E("What should I bring as a gift for our distributor in Tashkent?","Что бы такого привезти в подарок нашему дистрибьютору в Ташкенте?","타슈켄트 대리점에 선물로 뭘 가져가지?"),
 ],
 "life": [
  E("What should I make for dinner tonight?","Что бы приготовить сегодня на ужин?","오늘 저녁 뭐 만들지?"),
  E("What should we do this weekend?","Чем бы нам заняться на выходных?","이번 주말에 뭐 하지?"),
  E("What should I get my wife for her birthday?","Что подарить жене на день рождения?","아내 생일 선물로 뭘 사지?"),
  E("What should I order? Everything looks good.","Что бы заказать? Всё выглядит аппетитно.","뭐 시키지? 다 맛있어 보이네."),
 ],
 "dialogue": [
  D("A","We're going to the Ivanovs' for dinner on Saturday.","В субботу идём на ужин к Ивановым.","토요일에 이바노프 씨네 저녁 초대받았어요."),
  D("B","Oh, nice. What should we bring?","О, здорово. Что нам принести?","오, 좋네요. 뭘 가져가지?"),
  D("A","Maybe a bottle of wine or some dessert.","Может, бутылку вина или десерт.","와인 한 병이나 디저트 정도요."),
  D("B","Okay. And what should I wear? Is it formal?","Хорошо. А что мне надеть? Это официально?","알겠어요. 그리고 뭘 입지? 격식 있는 자리예요?", True),
 ],
 "notes": [
  N("Порядок: What should I + глагол без to. Ошибки: What should I to do? / What I should do?",
    "What should I + 동사원형 순서예요. What should I to do?나 What I should do?는 틀립니다."),
  N("В косвенном вопросе порядок прямой или с to: I don't know what I should do = I don't know what to do.",
    "문장 안에 넣을 때는 I don't know what I should do 또는 I don't know what to do라고 해요."),
  N("Официанту или эксперту вежливее: What would you recommend? / What do you suggest? А What should I…? — естественно с друзьями или как мысли вслух.",
    "식당 직원이나 전문가에게는 What would you recommend?가 더 공손해요. What should I…?는 친구에게 묻거나 혼잣말로 고민할 때 자연스럽습니다."),
 ],
 "quiz": [
  BUILD("Что мне приготовить на ужин?","저녁으로 뭘 만들지?","What should I cook for dinner?",["to","do","shall"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "What should I do now?","What I should do now?",
       "В прямом вопросе should стоит перед подлежащим: What should I…?",
       "직접 묻는 의문문에서는 should가 주어 앞에 와요."),
 ],
}

L[39] = {
 "key": ["for a change"],
 "meaning": N("Maybe I should … for a change — «может, для разнообразия…?»: предлагаете себе сделать что-то непривычное, выйти из рутины. for a change = «для разнообразия, не как обычно». Maybe I should + глагол без to звучит мягко, как раздумье.",
   "Maybe I should … for a change는 평소와 다르게 '오랜만에 ~나 해 볼까?' 하고 스스로에게 제안할 때 씁니다. for a change는 '기분 전환 삼아, 평소와 달리'라는 뜻이에요. Maybe I should + 동사원형은 고민하듯 부드럽게 들립니다."),
 "work": [
  E("Maybe I should call the distributor for a change, not email.","Может, для разнообразия позвонить дистрибьютору, а не писать?","오랜만에 대리점에 메일 말고 전화나 해 볼까?"),
  E("Maybe we should hold the dealer meeting in Almaty for a change.","Может, для разнообразия провести встречу дилеров в Алматы?","이번엔 색다르게 딜러 미팅을 알마티에서 해 볼까요?"),
  E("Maybe I should take the morning flight for a change.","Может, для разнообразия полететь утренним рейсом?","오랜만에 아침 비행기나 타 볼까?"),
  E("Maybe I should leave the office on time for a change.","Может, для разнообразия уйти с работы вовремя?","오랜만에 칼퇴나 해 볼까?"),
 ],
 "life": [
  E("Maybe I should cook dinner for a change.","Может, для разнообразия самому приготовить ужин?","오랜만에 저녁이나 해 볼까?"),
  E("Maybe we should go to Fukuoka for a change.","Может, для разнообразия съездить в Фукуоку?","이번엔 색다르게 후쿠오카나 가 볼까?"),
  E("Maybe I should take the subway for a change.","Может, для разнообразия поехать на метро?","오랜만에 지하철이나 타 볼까?"),
  E("Maybe I should try green tea for a change.","Может, для разнообразия попробовать зелёный чай?","오랜만에 녹차나 마셔 볼까?"),
 ],
 "dialogue": [
  D("A","What are you doing this weekend?","Что делаешь на выходных?","이번 주말에 뭐 해요?"),
  D("B","No plans. Maybe I should go hiking for a change.","Без планов. Может, для разнообразия в горы сходить.","계획 없어요. 오랜만에 등산이나 가 볼까 봐요."),
  D("A","Good idea. You're always working or traveling.","Хорошая мысль. Ты вечно то работаешь, то в разъездах.","좋은 생각이에요. 맨날 일 아니면 출장이잖아요."),
  D("B","Right. Maybe I should turn off my phone for a change, too.","Точно. Может, и телефон для разнообразия выключить.","맞아요. 오랜만에 핸드폰도 좀 꺼 둘까 봐요.", True),
 ],
 "notes": [
  N("for a change — не про «давно не виделись», а про отход от привычного. Для «давно не делал» есть другое: I haven't done this in ages / It's been a while since…",
    "여기서 '오랜만에'는 평소와 다르게 해 본다는 뜻이에요. 정말 오래 안 했다는 뜻이면 I haven't done this in ages나 It's been a while since…를 씁니다."),
  N("Фраза может звучать иронично: You're on time for a change! — намёк, что обычно человек опаздывает. С коллегами осторожнее.",
    "You're on time for a change!처럼 쓰면 '웬일로 제시간에 왔네'라는 비꼬는 말이 돼요. 직장 동료에게는 조심해서 쓰세요."),
  N("Maybe I should — мягкое предложение себе, Maybe we should / Why don't we … for a change? — предложение компании. Не теряйте артикль: for a change, а не for change.",
    "Maybe I should는 스스로에게, Maybe we should나 Why don't we…?는 함께하자고 제안할 때 써요. 관사 a를 빼고 for change라고 하지 마세요."),
 ],
 "quiz": [
  BUILD("Может, для разнообразия заказать пиццу?","오랜만에 피자나 시켜 볼까?","Maybe I should order pizza for a change.",["once","in","changes"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Maybe I should try something new for a change.","Maybe I should try something new for change.",
       "Устойчивое выражение — for a change, с артиклем a.",
       "고정 표현이라 관사 a를 넣어 for a change라고 해요."),
 ],
}

L[40] = {
 "key": ["trying to decide"],
 "meaning": N("I'm still trying to decide… — «я всё ещё решаю / пока не определился»: выбор ещё не сделан, вы взвешиваете варианты. Дальше идёт what/where/whether + to-инфинитив, if + предложение или between A and B. Звучит мягче и вежливее, чем просто I don't know.",
   "I'm still trying to decide…는 '아직 ~할지 고민 중이야'라고 결정을 못 내리고 따져 보는 중일 때 씁니다. 뒤에는 what/where/whether + to부정사, if + 문장, between A and B 등이 와요. 그냥 I don't know라고 하는 것보다 부드럽고 공손하게 들립니다."),
 "work": [
  E("I'm still trying to decide which distributor to work with in Peru.","Я всё ещё решаю, с каким дистрибьютором работать в Перу.","페루에서 어느 대리점이랑 일할지 아직 고민 중이에요."),
  E("We're still trying to decide whether to join the tender.","Мы всё ещё решаем, участвовать ли в тендере.","그 입찰에 참여할지 아직 고민 중이에요."),
  E("I'm still trying to decide between the trade shows in Moscow and Mexico City.","Всё ещё выбираю между выставками в Москве и Мехико.","모스크바 전시회랑 멕시코시티 전시회 중에 아직 고민 중이에요."),
  E("I'm still trying to decide how much of a discount to offer.","Я всё ещё думаю, какую скидку предложить.","할인을 얼마나 해 줄지 아직 고민 중이에요."),
 ],
 "life": [
  E("I'm still trying to decide what to wear tonight.","Я ещё не решил, что надеть вечером.","오늘 밤에 뭐 입을지 아직 고민 중이야."),
  E("We're still trying to decide whether to go to Osaka or Sapporo this winter.","Мы всё ещё решаем, куда поехать зимой — в Осаку или в Саппоро.","이번 겨울에 오사카 갈지 삿포로 갈지 아직 고민 중이야."),
  E("I'm still trying to decide which gym to join.","Я всё ещё выбираю, в какой спортзал записаться.","어느 헬스장에 등록할지 아직 고민 중이에요."),
  E("I'm still trying to decide what to get my son for Christmas.","Я ещё не решил, что подарить сыну на Рождество.","아들 크리스마스 선물로 뭘 사 줄지 아직 고민 중이야."),
 ],
 "dialogue": [
  D("A","Have you booked your flight for the expo yet?","Ты уже взял билеты на выставку?","박람회 비행기표 끊었어요?"),
  D("B","Not yet. I'm still trying to decide when to leave.","Ещё нет. Всё ещё решаю, когда вылетать.","아직요. 언제 출발할지 고민 중이에요."),
  D("A","The prices are going up, you know.","Цены-то растут, между прочим.","가격 오르고 있어요."),
  D("B","I know. I'm still trying to decide whether to go a day early.","Знаю. Всё ещё думаю, не вылететь ли на день раньше.","알아요. 하루 일찍 갈지 아직 고민 중이에요.", True),
 ],
 "notes": [
  N("Что ставить после decide: what/where/when + to (what to wear), whether + to или предложение (whether to go), between A and B, on + существительное (decide on the budget).",
    "decide 뒤에는 의문사 + to부정사(what to wear), whether + to부정사/문장(whether to go), between A and B, on + 명사(decide on the budget)가 올 수 있어요."),
  N("Удобная вежливая «пауза» с клиентами и поставщиками: I'm still trying to decide — звучит конструктивно, в отличие от резкого I don't know. Можно добавить: Let me get back to you.",
    "고객이나 공급업체에게 답을 미룰 때 I don't know보다 훨씬 부드러워요. Let me get back to you(다시 연락드릴게요)를 덧붙이면 좋습니다."),
  N("Близкие фразы: I haven't decided yet — нейтральный факт; I can't decide — «не могу выбрать», будто застрял; I'm thinking about -ing — «подумываю о…». still подчёркивает, что раздумья затянулись.",
    "I haven't decided yet은 단순히 아직 안 정했다는 사실, I can't decide는 도저히 못 고르겠다는 느낌, I'm thinking about -ing는 '~할까 생각 중'이에요. still은 고민이 길어지고 있다는 느낌을 더합니다."),
 ],
 "quiz": [
  BUILD("Я всё ещё решаю, что купить.","아직 뭘 살지 고민 중이에요.","I'm still trying to decide what to buy.",["deciding","for","buying"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "I'm still trying to decide what to do.","I'm still trying to decide what do I do.",
       "После decide нужна конструкция what to do (или what I should do), а не вопросительный порядок.",
       "decide 뒤에는 what to do(또는 what I should do)를 쓰고, 의문문 어순은 쓰지 않아요."),
 ],
}
