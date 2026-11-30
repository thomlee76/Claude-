# -*- coding: utf-8 -*-
from _helpers import E, D, N, BUILD, PICK
L = {}

L[41] = {
 "key": ["might have to"],
 "meaning": N("might have to + глагол — «возможно, придётся…». Мягко сообщаем о вероятной необходимости: планы могут измениться, решение ещё не окончательное. Сравните: I have to — точно придётся, I might have to — не исключено.",
   "might have to + 동사원형은 '~해야 할지도 몰라요'라는 뜻으로, 아직 확실하진 않지만 그렇게 해야 할 가능성이 있을 때 씁니다. have to만 쓰면 '반드시 해야 한다'로 단정적으로 들리지만, might를 붙이면 상황이 바뀔 수 있다는 여지를 남겨요. 약속을 미루거나 미리 양해를 구할 때 아주 유용합니다."),
 "work": [
  E("I might have to fly to Almaty next week.","Возможно, на следующей неделе придётся лететь в Алматы.","다음 주에 알마티에 가야 할 수도 있겠어요."),
  E("We might have to push the shipment to next month.","Возможно, отгрузку придётся перенести на следующий месяц.","선적을 다음 달로 미뤄야 할 수도 있겠어요."),
  E("The distributor might have to renew the registration first.","Дистрибьютору, возможно, сначала придётся продлить регистрационное удостоверение.","대리점이 먼저 등록증을 갱신해야 할 수도 있어요."),
  E("We might have to lower the price to win this tender.","Чтобы выиграть этот тендер, возможно, придётся снизить цену.","이번 입찰 따려면 가격을 낮춰야 할 수도 있겠어요."),
 ],
 "life": [
  E("Honey, I might have to work late tonight.","Дорогая, похоже, сегодня придётся задержаться на работе.","여보, 나 오늘 야근해야 할 수도 있겠어."),
  E("We might have to cancel our dinner plans.","Похоже, нам придётся отменить ужин.","저녁 약속 취소해야 할 수도 있겠어요."),
  E("I might have to buy a new phone.","Похоже, придётся покупать новый телефон.","휴대폰 새로 사야 할 수도 있겠어."),
  E("You might have to see a doctor about that.","С этим, наверное, придётся сходить к врачу.","그건 병원에 가 봐야 할 수도 있겠는데요."),
 ],
 "dialogue": [
  D("A","Are we still on for Saturday?","В субботу всё в силе?","토요일 약속 그대로죠?"),
  D("B","Actually, I might have to go on a business trip.","Слушай, возможно, мне придётся поехать в командировку.","사실 출장 가야 할 수도 있을 것 같아요."),
  D("A","Oh no. When will you know for sure?","Ох. А когда будет точно известно?","아이고, 언제 확실히 알 수 있어요?"),
  D("B","By Thursday. We might have to reschedule, sorry.","К четвергу. Возможно, придётся перенести, извини.","목요일까지는요. 약속을 다시 잡아야 할 수도 있겠네요, 미안해요.", True),
 ],
 "notes": [
  N("Отрицание: might not have to — «может, и не придётся». We might not have to pay for shipping — хорошая новость, сказанная осторожно.",
    "부정형은 might not have to예요. '~안 해도 될지도 몰라요'라는 뜻으로, 좋은 소식을 조심스럽게 전할 때 써요."),
  N("may have to — то же самое, чуть формальнее; might — самый разговорный вариант. Не путайте с must: это уверенность или жёсткая обязанность.",
    "may have to도 같은 뜻이지만 조금 더 격식 있게 들려요. must는 강한 의무나 확신이라서 의미가 달라요."),
  N("После might — всегда начальная форма: might have to, а не might has to или might to have. Это частая ошибка.",
    "might 뒤에는 항상 동사원형이 와요. might has to나 might to have는 틀린 표현이에요."),
 ],
 "quiz": [
  BUILD("Возможно, мне придётся задержаться на работе.","야근해야 할 수도 있겠어요.","I might have to work late.",["has","must","maybe"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "We might have to cancel the trip.","We might has to cancel the trip.",
       "После might — всегда начальная форма глагола: have, а не has.",
       "might 같은 조동사 뒤에는 동사원형 have가 와요."),
 ],
}

L[42] = {
 "key": ["wouldn't hurt"],
 "meaning": N("It wouldn't hurt to + глагол — «не помешало бы…», «хуже не будет, если…». Так мягко советуют что-то разумное, не давя на собеседника. Подлежащее здесь формальное it, а hurt значит «навредить».",
   "It wouldn't hurt to + 동사원형은 '~해서 손해 볼 건 없죠', '~해 두는 것도 나쁘지 않아요'라는 뜻이에요. 강요하지 않고 부드럽게 조언하거나 제안할 때 원어민이 자주 씁니다. 가정의 would를 쓰기 때문에 hurt는 원형 그대로 쓰고, 뒤에는 to + 동사원형이 와요."),
 "work": [
  E("It wouldn't hurt to send the distributor a payment reminder.","Не помешает напомнить дистрибьютору об оплате.","대리점에 결제 리마인드 한 번 보내서 나쁠 건 없죠."),
  E("It wouldn't hurt to bring extra brochures to the expo.","Не помешает взять на выставку побольше брошюр.","전시회에 브로셔 넉넉히 가져가서 나쁠 건 없죠."),
  E("It wouldn't hurt to pack a few spare parts for the trip.","Не помешает взять в поездку пару запчастей.","출장 갈 때 예비 부품 몇 개 챙겨 가서 나쁠 건 없죠."),
  E("It wouldn't hurt to do one more training session for the radiographers.","Не помешает провести для рентгенлаборантов ещё одно обучение.","방사선사들 대상으로 교육 한 번 더 해서 나쁠 건 없죠."),
 ],
 "life": [
  E("It wouldn't hurt to bring an umbrella.","Зонт взять не помешает.","우산 챙긴다고 나쁠 건 없지."),
  E("It wouldn't hurt to call your mom more often.","Не помешало бы почаще звонить маме.","어머니한테 좀 더 자주 전화해서 나쁠 건 없지."),
  E("It wouldn't hurt to book the hotel in Osaka early.","Не помешает забронировать отель в Осаке заранее.","오사카 호텔 미리 예약해 둬서 나쁠 건 없지."),
  E("It wouldn't hurt to go to bed a little earlier.","Не помешало бы ложиться чуть пораньше.","좀 일찍 자서 나쁠 건 없지."),
 ],
 "dialogue": [
  D("A","I'm not sure the distributor will give us a discount.","Не уверен, что дистрибьютор даст скидку.","대리점이 할인해 줄지 모르겠어요."),
  D("B","Well, it wouldn't hurt to ask.","Ну, спросить-то не помешает.","글쎄요, 물어봐서 나쁠 건 없죠."),
  D("A","True. Should I call or email them?","Тоже верно. Позвонить или написать?","맞아요. 전화할까요, 메일 보낼까요?"),
  D("B","Email first, but it wouldn't hurt to follow up with a call.","Сначала письмо, но потом не помешает и позвонить.","먼저 메일 보내고, 전화로 한 번 더 챙겨서 나쁠 건 없죠.", True),
 ],
 "notes": [
  N("Похожее: It couldn't hurt to… — почти то же самое. It doesn't hurt to… звучит как общее правило («никогда не вредно»), а wouldn't — совет для конкретной ситуации.",
    "It couldn't hurt to~도 거의 같은 뜻이에요. It doesn't hurt to~는 일반적인 진리처럼, wouldn't는 지금 이 상황에 대한 제안처럼 들려요."),
  N("It wouldn't hurt you to… с указанием человека звучит как упрёк: «тебе бы не мешало…». Для вежливого совета лучше без you.",
    "It wouldn't hurt you to~처럼 사람을 넣으면 '너 좀 ~해라'는 핀잔처럼 들릴 수 있어요. 공손하게 조언할 때는 you 없이 쓰세요."),
  N("Подлежащее — формальное it. Ошибка: I wouldn't hurt to ask — так получается «я бы не навредил спросить».",
    "주어는 형식상의 it이에요. I wouldn't hurt to ask처럼 주어를 I로 바꾸면 틀린 문장이 돼요."),
 ],
 "quiz": [
  BUILD("Спросить не помешает.","물어봐서 나쁠 건 없죠.","It wouldn't hurt to ask.",["doesn't","asking","I"]),
  PICK("Как мягко посоветовать перепроверить?","부드럽게 다시 확인해 보라고 할 때는?",
       "It wouldn't hurt to double-check.","I wouldn't hurt to double-check.",
       "В этом выражении подлежащее — формальное it, а не I.",
       "이 표현의 주어는 I가 아니라 형식상의 it이에요."),
 ],
}

L[43] = {
 "key": ["I'll just"],
 "meaning": N("I think I'll just… / I guess I'll just… — «пожалуй, я просто…», «ладно, тогда просто…». Так объявляют решение, принятое прямо сейчас, часто после колебаний или когда другой вариант не сработал. just подчёркивает самый простой выход, а I guess добавляет оттенок «ничего не поделаешь».",
   "I think I'll just~ / I guess I'll just~는 '그냥 ~해야겠다', '그냥 ~할래'라는 뜻이에요. 고민하다가 그 자리에서 내린 결정을 말할 때 씁니다. will은 말하는 순간 정한 일에 쓰고, just는 '복잡하게 말고 그냥'이라는 느낌, I guess는 '어쩔 수 없지' 하는 체념의 뉘앙스를 더해요."),
 "work": [
  E("I guess I'll just send the quote by email.","Ладно, тогда просто отправлю КП по почте.","그냥 견적서를 메일로 보내야겠네요."),
  E("Nobody's answering. I guess I'll just try Tashkent tomorrow.","Никто не отвечает. Ладно, наберу Ташкент завтра.","아무도 안 받네요. 그냥 내일 타슈켄트에 다시 걸어야겠어요."),
  E("I think I'll just join the call from the hotel.","Пожалуй, я просто подключусь к звонку из отеля.","그냥 호텔에서 화상회의 들어가야겠어요."),
  E("I think I'll just ask the engineer to check it on site.","Пожалуй, просто попрошу инженера проверить на месте.","그냥 엔지니어한테 현장에서 확인해 달라고 해야겠어요."),
 ],
 "life": [
  E("I think I'll just order pizza tonight.","Пожалуй, сегодня просто закажу пиццу.","오늘은 그냥 피자 시켜 먹어야겠다."),
  E("It's pouring. I guess I'll just skip the gym.","Льёт как из ведра. Ладно, пропущу спортзал.","비가 쏟아지네. 그냥 헬스 빠져야겠다."),
  E("I guess I'll just walk to the station.","Ну, тогда просто дойду до станции пешком.","그냥 역까지 걸어가야겠다."),
  E("I think I'll just stay home this weekend.","Пожалуй, на выходных просто посижу дома.","이번 주말엔 그냥 집에 있어야겠어요."),
 ],
 "dialogue": [
  D("A","The taxi line is huge.","Очередь на такси огромная.","택시 줄 엄청 기네요."),
  D("B","Yeah. I guess I'll just take the train.","Ага. Ладно, поеду на поезде.","그러게요. 그냥 기차 타야겠어요."),
  D("A","Good idea. I'm going to grab a coffee first.","Хорошая мысль. А я сначала возьму кофе.","좋은 생각이에요. 전 먼저 커피 하나 사려고요."),
  D("B","I think I'll just head straight to the hotel.","А я, пожалуй, сразу в отель.","전 그냥 바로 호텔로 가야겠어요.", True),
 ],
 "notes": [
  N("Здесь нужно именно will (I'll): решение принято в момент речи. I'm going to говорят о плане, обдуманном заранее.",
    "말하는 순간 정한 일이라서 will(I'll)을 써요. 미리 계획해 둔 일이라면 be going to가 더 자연스러워요."),
  N("I think I'll… звучит нейтрально и вежливо, I guess I'll… — с ноткой «раз уж так вышло». В ресторане удобно: I think I'll just have the soup.",
    "I think I'll~은 중립적이고 공손하게, I guess I'll~은 '상황이 이러니 어쩔 수 없지'라는 느낌이에요. 식당에서 I think I'll just have the soup처럼 주문하면 자연스러워요."),
  N("Без just фраза тоже верна, но just делает её мягче: «да просто…». Ставьте just после I'll, перед глаголом: I'll just stay, а не Just I'll stay.",
    "just 없이도 맞는 문장이지만, just를 넣으면 '그냥'이라는 가볍고 부드러운 느낌이 살아나요. just는 I'll 뒤, 동사 앞에 둬요."),
 ],
 "quiz": [
  BUILD("Пожалуй, я сегодня просто останусь дома.","오늘은 그냥 집에 있어야겠어요.","I think I'll just stay home tonight.",["going","am","will"]),
  PICK("Вы только что решили — как сказать «Тогда просто возьму такси»?","방금 결정했을 때 '그냥 택시 타야겠다'는?",
       "I guess I'll just take a taxi.","I guess I just take a taxi.",
       "Решение, принятое в момент речи, — will: I'll just take…",
       "말하는 순간 내린 결정에는 will을 써요."),
 ],
}

L[44] = {
 "key": ["been meaning to"],
 "meaning": N("I've been meaning to + глагол — «я давно собирался…», «всё хотел…». Так говорят о деле, которое давно в планах, но до него никак не доходят руки. Часто звучит, когда собеседник сам напомнил: «О, я как раз хотел тебе позвонить!»",
   "I've been meaning to + 동사원형은 '안 그래도 ~하려고 했어요', '계속 ~하려던 참이었어요'라는 뜻이에요. 한동안 마음먹고 있었지만 아직 못 한 일을 말할 때 씁니다. 현재완료진행형이라서 '예전부터 지금까지 계속'이라는 느낌이 들어가요."),
 "work": [
  E("I've been meaning to update the price list for Brazil.","Я давно собирался обновить прайс-лист для Бразилии.","안 그래도 브라질 가격표 업데이트하려고 했어요."),
  E("I've been meaning to ask you about the payment schedule.","Я как раз давно хотел спросить вас о графике платежей.","안 그래도 결제 일정 여쭤보려고 했어요."),
  E("I've been meaning to visit the hospital in Tashkent.","Я давно собирался съездить в больницу в Ташкенте.","안 그래도 타슈켄트 병원에 한번 가 보려고 했어요."),
  E("I've been meaning to go over the check-up center's monthly report.","Всё собирался посмотреть месячный отчёт чекап-центра.","안 그래도 검진센터 월간 보고서 검토하려고 했어요."),
 ],
 "life": [
  E("I've been meaning to clean out the garage.","Давно собирался разобрать гараж.","안 그래도 차고 정리하려고 했어."),
  E("I've been meaning to call my parents this week.","Всё хотел на этой неделе позвонить родителям.","안 그래도 이번 주에 부모님께 전화드리려고 했어요."),
  E("I've been meaning to try that new ramen place.","Давно хотел сходить в ту новую раменную.","안 그래도 그 새로 생긴 라멘집 가 보려고 했어."),
  E("I've been meaning to sign up for Japanese lessons.","Я всё собирался записаться на японский.","안 그래도 일본어 수업 등록하려고 했어요."),
 ],
 "dialogue": [
  D("A","Hey, did you ever look at the contract I sent?","Слушай, ты посмотрел договор, который я прислал?","저기, 제가 보낸 계약서 보셨어요?"),
  D("B","Not yet, sorry. I've been meaning to.","Ещё нет, извини. Всё собирался.","아직요, 죄송해요. 안 그래도 보려고 했는데."),
  D("A","No rush. Just let me know by Friday.","Не к спеху. Просто дай знать до пятницы.","급한 건 아니에요. 금요일까지만 알려 주세요."),
  D("B","Will do. I've been meaning to call you about it anyway.","Обязательно. Я как раз собирался тебе по этому поводу позвонить.","그럴게요. 안 그래도 그 건으로 전화드리려고 했어요.", True),
 ],
 "notes": [
  N("Фразу можно оборвать на to: I've been meaning to. — «всё собирался», когда из контекста ясно, о чём речь.",
    "문맥상 무엇인지 분명하면 I've been meaning to.로 끝내도 돼요. '안 그래도 하려고 했어요'라는 뜻이에요."),
  N("Сравните: I was going to call you — «я собирался позвонить» (разовый план, который не случился). I've been meaning to — намерение тянется уже давно.",
    "I was going to~는 '~하려고 했었다'로 한 번의 계획을, I've been meaning to~는 꽤 오래전부터 마음먹고 있던 일을 말해요."),
  N("Типичная ошибка — I've been meaning to calling you. После to — только начальная форма: to call.",
    "to 뒤에 -ing를 붙이는 실수가 많아요. I've been meaning to call처럼 동사원형을 쓰세요."),
 ],
 "quiz": [
  BUILD("Я давно собирался тебе позвонить.","안 그래도 전화하려고 했어.","I've been meaning to call you.",["calling","was","mean"]),
  PICK("«Я как раз хотел тебя спросить» — что естественно?","'안 그래도 물어보려고 했어요'는?",
       "I've been meaning to ask you.","I've meant to asking you.",
       "Нужна конструкция have been meaning + to + глагол.",
       "have been meaning to + 동사원형 형태로 써야 해요."),
 ],
}

L[45] = {
 "key": ["decided to", "decided not to"],
 "meaning": N("I decided to + глагол — «я решил…». Сообщаем о принятом решении и о том, что будем делать дальше. Отрицательное решение — I decided not to… (not стоит перед to). Даже если решение свежее, в разговоре обычно говорят в прошедшем: decided.",
   "I decided to + 동사원형은 '~하기로 했어요'라는 뜻으로, 이미 내린 결정을 알릴 때 써요. '~안 하기로 했다'는 not을 to 앞에 넣어 I decided not to~라고 합니다. 한국어로는 현재처럼 들려도 영어에서는 보통 과거형 decided를 써요."),
 "work": [
  E("We decided to keep a stock of spare parts in Almaty.","Мы решили держать запас запчастей в Алматы.","알마티에 예비 부품 재고를 두기로 했어요."),
  E("We decided not to bid on the tender in Peru this time.","В этот раз мы решили не участвовать в тендере в Перу.","이번엔 페루 입찰에 참여하지 않기로 했어요."),
  E("I decided to visit the dealer in Mexico City myself.","Я решил сам съездить к дилеру в Мехико.","멕시코시티 딜러한테는 제가 직접 가기로 했어요."),
  E("Our executives decided to give them a five percent discount.","Руководство решило дать им скидку пять процентов.","경영진이 그쪽에 5% 할인해 주기로 했어요."),
 ],
 "life": [
  E("I decided to stop drinking coffee after lunch.","Я решил не пить кофе после обеда.","점심 이후엔 커피 안 마시기로 했어요."),
  E("We decided not to go anywhere this weekend.","Мы решили на эти выходные никуда не ехать.","이번 주말엔 아무 데도 안 가기로 했어요."),
  E("I decided to take the kids to Japan in the spring.","Я решил весной свозить детей в Японию.","봄에 애들 데리고 일본 가기로 했어요."),
  E("My wife decided not to cook tonight, so we're ordering in.","Жена решила сегодня не готовить, так что закажем еду.","아내가 오늘은 요리 안 하기로 해서 배달시켜 먹을 거예요."),
 ],
 "dialogue": [
  D("A","So, are you going to the conference in Dubai?","Ну что, поедешь на конференцию в Дубай?","그래서 두바이 학회 가요?"),
  D("B","No, I decided to skip it this year.","Нет, в этом году решил пропустить.","아뇨, 올해는 건너뛰기로 했어요."),
  D("A","Really? What made you decide that?","Правда? Почему так решил?","정말요? 왜 그렇게 결정했어요?"),
  D("B","I decided to focus on our clients in Kazakhstan instead.","Решил вместо этого сосредоточиться на клиентах в Казахстане.","대신 카자흐스탄 고객들한테 집중하기로 했어요.", True),
 ],
 "notes": [
  N("I decided to… — сообщаем факт решения; I've decided to… — подчёркиваем, что решение принято и в силе сейчас: I've decided to sell my car.",
    "I decided to~는 결정한 사실을, I've decided to~는 '이제 마음을 굳혔다'는 현재의 결과를 강조해요."),
  N("Ошибка: I decided to not go. В нормальной речи — I decided not to go.",
    "'안 하기로 했다'는 not을 to 앞에 둬서 I decided not to go라고 해요."),
  N("Похожее: I made up my mind to… — «я твёрдо решил», звучит эмоциональнее. Для обычных планов подойдёт и I'm going to…",
    "I made up my mind to~는 '마음을 굳혔다'는 좀 더 강한 표현이에요. 단순히 앞으로의 계획을 말할 때는 I'm going to~도 써요."),
 ],
 "quiz": [
  BUILD("Я решил не идти на вечеринку.","파티에 안 가기로 했어.","I decided not to go to the party.",["going","didn't","decide"]),
  PICK("«Мы решили остаться ещё на день» — что верно?","'하루 더 있기로 했어요'는?",
       "We decided to stay one more day.","We decided staying one more day.",
       "После decide — to + глагол, а не -ing.",
       "decide 뒤에는 -ing가 아니라 to + 동사원형이 와요."),
 ],
}

L[46] = {
 "key": ["I promise"],
 "meaning": N("I promise I'll + глагол — «обещаю, я…», «я обязательно…». Так дают твёрдое обещание или успокаивают собеседника. Will здесь обязателен: обещание всегда о будущем. Пообещать, что чего-то не будет, — I promise I won't…",
   "I promise I'll + 동사원형은 '꼭 ~할게요', '약속해요, ~할게요'라는 뜻이에요. 상대를 안심시키거나 다짐할 때 씁니다. 약속은 미래의 일이므로 will(I'll)을 꼭 넣고, '절대 안 ~할게'는 I promise I won't~라고 해요."),
 "work": [
  E("I promise I'll send you the revised quote today.","Обещаю, сегодня пришлю исправленное КП.","수정 견적서 오늘 꼭 보내 드릴게요."),
  E("I promise I'll get you the spare parts by Friday.","Обещаю, запчасти будут у вас к пятнице.","금요일까지 예비 부품 꼭 받으시게 할게요."),
  E("I promise I won't share these prices with other dealers.","Обещаю, я не покажу эти цены другим дилерам.","이 가격은 다른 딜러들한테 절대 공유 안 할게요."),
  E("I promise I'll come to the hospital after the installation.","Обещаю, после монтажа сам приеду в больницу.","설치 끝나면 병원에 꼭 직접 찾아뵐게요."),
 ],
 "life": [
  E("I promise I'll be home before dinner.","Обещаю, буду дома до ужина.","저녁 전에는 꼭 집에 갈게."),
  E("I promise I'll take you to the zoo on Sunday.","Обещаю, в воскресенье свожу тебя в зоопарк.","일요일에 꼭 동물원 데려갈게."),
  E("I promise I won't be late this time.","Обещаю, в этот раз не опоздаю.","이번엔 절대 안 늦을게."),
  E("I promise I'll call you as soon as I land.","Обещаю, позвоню, как только приземлюсь.","도착하자마자 꼭 전화할게."),
 ],
 "dialogue": [
  D("A","Dad, are you going to miss my recital again?","Пап, ты опять пропустишь мой концерт?","아빠, 이번 발표회도 못 와?"),
  D("B","No way. I promise I'll be there this time.","Ни за что. Обещаю, в этот раз приду.","절대 안 빠져. 이번엔 꼭 갈게."),
  D("A","What if you have a business trip?","А если у тебя будет командировка?","출장 생기면 어떡해?"),
  D("B","I promise I'll reschedule it. You come first.","Обещаю, перенесу её. Ты для меня важнее.","꼭 출장 미룰게. 네가 먼저야.", True),
 ],
 "notes": [
  N("Вариант I promise to call you тоже верен, но звучит чуть официальнее. В живой речи чаще I promise I'll…",
    "I promise to call you도 맞지만 조금 딱딱하게 들려요. 일상 대화에서는 I promise I'll~이 더 자연스러워요."),
  N("Без will нельзя: I promise I call you — ошибка, ведь обещание касается будущего.",
    "약속은 미래의 일이라 will이 필요해요. I promise I call you는 틀린 문장이에요."),
  N("Для усиления: I promise you I'll…, I swear I'll… (эмоциональнее). В деловом письме спокойнее: I'll make sure to…",
    "더 강조하려면 I promise you I'll~, I swear I'll~을 써요. 비즈니스 메일에서는 I'll make sure to~가 더 무난해요."),
 ],
 "quiz": [
  BUILD("Обещаю, позвоню тебе вечером.","오늘 밤에 꼭 전화할게.","I promise I'll call you tonight.",["calling","promised","will"]),
  PICK("Что звучит правильно?","어느 쪽이 맞을까요?",
       "I promise I won't tell anyone.","I promise I don't tell anyone.",
       "Обещание касается будущего, поэтому won't.",
       "약속은 미래의 일이라 won't를 써요."),
 ],
}

L[47] = {
 "key": ["never", "again"],
 "meaning": N("I'm never + -ing + again — «больше никогда не буду…», «ни за что больше не…». Эмоциональный зарок после неудачного опыта: плохая еда, тяжёлый перелёт, похмелье. Present Continuous здесь передаёт уже принятое твёрдое решение о будущем.",
   "I'm never + -ing + again은 '다시는 ~ 안 해', '두 번 다시 ~ 안 할 거야'라는 뜻이에요. 안 좋은 경험을 하고 나서 감정적으로 다짐할 때 써요. 현재진행형이 이미 마음먹은 미래 계획을 나타내기 때문에 '절대 안 한다'는 단호함이 느껴져요."),
 "work": [
  E("I'm never booking a six a.m. flight again.","Больше никогда не возьму рейс в шесть утра.","다시는 새벽 6시 비행기 예약 안 해요."),
  E("I'm never shipping without a signed contract again.","Больше никогда не буду отгружать без подписанного контракта.","다시는 계약서 사인 없이 선적 안 해요."),
  E("I'm never using that freight forwarder again.","Больше никогда не буду работать с этим экспедитором.","다시는 그 포워더 안 써요."),
  E("I'm never doing a demo without testing the software again.","Больше ни за что не буду проводить демо, не проверив софт.","다시는 소프트웨어 테스트 안 하고 시연 안 해요."),
 ],
 "life": [
  E("I'm never eating that much ramen again.","Больше никогда не съем столько рамена.","다시는 라멘 그렇게 많이 안 먹어."),
  E("I'm never going to the mall on a Saturday again.","Больше никогда не пойду в торговый центр в субботу.","다시는 토요일에 쇼핑몰 안 가."),
  E("I'm never letting the kids pick the movie again.","Больше никогда не дам детям выбирать фильм.","다시는 애들한테 영화 고르라고 안 해."),
  E("I'm never driving to work in the snow again.","Больше никогда не поеду на работу на машине в снегопад.","다시는 눈 오는 날 차 끌고 출근 안 해."),
 ],
 "dialogue": [
  D("A","How was the karaoke last night?","Ну как вчера караоке?","어젯밤 노래방 어땠어?"),
  D("B","Fun, but I'm never singing in front of my boss again.","Весело, но больше никогда не буду петь при начальнике.","재밌었는데, 다시는 부장님 앞에서 노래 안 해."),
  D("A","Ha! Was it that bad?","Ха! Так всё плохо было?","하하! 그렇게 별로였어?"),
  D("B","Worse. And I'm never drinking soju on a weeknight again.","Ещё хуже. И больше никогда не пью соджу в будний день.","더 심했어. 그리고 평일엔 다시는 소주 안 마셔.", True),
 ],
 "notes": [
  N("Можно и с will: I'll never eat there again — смысл тот же. Вариант с -ing звучит живее и решительнее, как уже принятое решение.",
    "I'll never eat there again도 같은 뜻이에요. 진행형 버전이 더 생생하고, 이미 굳힌 결심처럼 들려요."),
  N("never уже отрицание — не добавляйте not: I'm not never going — ошибка.",
    "never 자체가 부정이라서 not을 또 붙이면 안 돼요. I'm not never going은 틀린 문장이에요."),
  N("Часто говорят полушутя, с преувеличением: I'm never eating again! — после огромного ужина. Мягче: I don't think I'll… again.",
    "과식한 뒤 I'm never eating again!처럼 반농담으로 과장해서 많이 써요. 좀 더 부드럽게는 I don't think I'll~ again이라고 해요."),
 ],
 "quiz": [
  BUILD("Больше никогда там не буду есть.","거기서 다시는 안 먹어.","I'm never eating there again.",["not","eat","ever"]),
  PICK("Как сказать «Больше никогда не полечу этой авиакомпанией»?","'그 항공사는 다시는 안 타'는?",
       "I'm never flying with them again.","I'm not never flying with them again.",
       "never уже содержит отрицание, второе not не нужно.",
       "never에 이미 부정의 뜻이 있어서 not을 또 쓰지 않아요."),
 ],
}

L[48] = {
 "key": ["Let's not"],
 "meaning": N("Let's not + глагол — «давай не будем…». Предлагаем вместе чего-то не делать: не спорить, не спешить, не тратить лишнего. not ставится сразу после Let's. Звучит мягко и по-командному — «мы», а не «ты».",
   "Let's not + 동사원형은 '우리 ~하지 말자'라는 뜻이에요. 함께 어떤 행동을 피하자고 부드럽게 제안할 때 씁니다. not은 Let's 바로 뒤에 오고, '너 하지 마'가 아니라 '우리'를 주어로 해서 덜 명령적으로 들려요."),
 "work": [
  E("Let's not lower the price before they even ask.","Давай не будем снижать цену, пока они даже не попросили.","저쪽에서 말도 안 했는데 가격부터 내리지는 말죠."),
  E("Let's not promise a delivery date we can't keep.","Давай не будем обещать срок поставки, который не выдержим.","못 지킬 납기는 약속하지 말자고요."),
  E("Let's not ship anything until the payment comes in.","Давай ничего не отгружать, пока не придёт оплата.","대금 들어오기 전까지는 아무것도 선적하지 맙시다."),
  E("Let's not set the call for seven a.m. their time.","Давай не будем ставить звонок на семь утра по их времени.","그쪽 시간으로 아침 7시에 통화 잡지는 맙시다."),
 ],
 "life": [
  E("Let's not eat out tonight.","Давай сегодня не пойдём в ресторан.","오늘은 외식하지 말자."),
  E("Let's not tell the kids until it's confirmed.","Давай не будем говорить детям, пока не станет точно известно.","확정될 때까지 애들한테는 말하지 말자."),
  E("Let's not fight about the dishes again.","Давай не будем опять ссориться из-за посуды.","설거지 때문에 또 싸우지 말자."),
  E("Let's not stay up too late tonight.","Давай сегодня не будем засиживаться допоздна.","오늘은 너무 늦게까지 깨어 있지 말자."),
 ],
 "dialogue": [
  D("A","Should we offer them a bigger discount?","Может, предложим им скидку побольше?","할인을 더 해 줄까요?"),
  D("B","Let's not panic. They haven't said no yet.","Давай не будем паниковать. Они ещё не отказали.","당황하지 말죠. 아직 거절한 것도 아니잖아요."),
  D("A","Fair enough. So what should we do?","Справедливо. Тогда что делаем?","그건 그렇네요. 그럼 어떻게 할까요?"),
  D("B","Let's not change anything until we hear from them.","Давай ничего не менять, пока они не ответят.","연락 올 때까지 아무것도 바꾸지 말죠.", True),
 ],
 "notes": [
  N("Let's don't… иногда слышно в американской разговорной речи, но это нестандартно. Безопасный вариант — всегда Let's not…",
    "Let's don't~는 미국 구어에서 가끔 들리지만 비표준이에요. 항상 Let's not~을 쓰는 게 안전해요."),
  N("Don't… — запрет собеседнику; Let's not… — предложение, включающее и вас. Поэтому Let's not звучит дипломатичнее, особенно на переговорах.",
    "Don't~는 상대에게 하는 금지, Let's not~은 나도 포함한 제안이에요. 그래서 회의나 협상에서 훨씬 부드럽게 들려요."),
  N("Удобная фраза, чтобы закрыть неприятную тему: Let's not go there. — «Давай не будем об этом».",
    "불편한 화제를 피하고 싶을 때 Let's not go there.라고 하면 '그 얘긴 하지 말자'라는 뜻이 돼요."),
 ],
 "quiz": [
  BUILD("Давай сегодня не будем говорить о работе.","오늘 밤엔 일 얘기 하지 말자.","Let's not talk about work tonight.",["don't","do","talking"]),
  PICK("Что звучит правильно?","어느 쪽이 맞을까요?",
       "Let's not rush into anything.","Let's no rush into anything.",
       "Отрицание после Let's — not, а не no.",
       "Let's 뒤의 부정은 no가 아니라 not이에요."),
 ],
}

L[49] = {
 "key": ["don't think I can", "don't think we can"],
 "meaning": N("I don't think I can + глагол — «боюсь, я не смогу…», «вряд ли я смогу…». Вежливый способ отказаться или признаться, что что-то не по силам. В английском отрицание ставят в think, а не во вторую часть: I don't think I can, а не I think I can't.",
   "I don't think I can + 동사원형은 '~ 못 할 것 같아요'라는 뜻이에요. 정중하게 거절하거나 자신 없음을 표현할 때 씁니다. 영어에서는 보통 think 쪽을 부정해서 I don't think I can이라고 하고, I think I can't는 어색하게 들려요."),
 "work": [
  E("I don't think we can go below this price.","Боюсь, ниже этой цены мы опуститься не сможем.","이 가격 밑으로는 못 내려갈 것 같아요."),
  E("I don't think we can ship before the end of the month.","Вряд ли мы сможем отгрузить до конца месяца.","월말 전에는 선적 못 할 것 같아요."),
  E("I don't think I can join a call at two a.m.","Боюсь, к звонку в два ночи я подключиться не смогу.","새벽 2시 통화는 못 들어갈 것 같아요."),
  E("I don't think we can offer free training this time.","Боюсь, в этот раз бесплатное обучение мы предложить не сможем.","이번엔 무상 교육은 못 해 드릴 것 같아요."),
 ],
 "life": [
  E("I don't think I can finish this whole pizza.","Вряд ли я осилю всю эту пиццу.","이 피자 다 못 먹을 것 같아."),
  E("I don't think I can make it to the game on Saturday.","Боюсь, на матч в субботу я не успею.","토요일 경기엔 못 갈 것 같아."),
  E("I don't think we can afford a bigger apartment yet.","Вряд ли мы пока потянем квартиру побольше.","아직은 더 큰 집은 감당 못 할 것 같아."),
  E("I don't think I can run five kilometers today.","Вряд ли я сегодня пробегу пять километров.","오늘은 5킬로 못 뛸 것 같아."),
 ],
 "dialogue": [
  D("A","Are you coming to the team dinner on Friday?","Придёшь на ужин с командой в пятницу?","금요일 팀 회식 와요?"),
  D("B","I don't think I can. I fly to Moscow that night.","Вряд ли. Я в тот вечер лечу в Москву.","못 갈 것 같아요. 그날 밤에 모스크바 가거든요."),
  D("A","Oh, too bad. What about Saturday brunch?","Жаль. А бранч в субботу?","아쉽네요. 토요일 브런치는요?"),
  D("B","I don't think I can make that either. Next time!","Боюсь, и туда не успею. В следующий раз!","그것도 못 갈 것 같아요. 다음에 꼭요!", True),
 ],
 "notes": [
  N("Русскоязычные и корейцы часто говорят I think I can't… По-английски естественнее перенести отрицание: I don't think I can…",
    "한국어 순서대로 I think I can't~라고 하기 쉬운데, 영어에서는 I don't think I can~이 훨씬 자연스러워요."),
  N("Для отказа это мягче, чем прямое I can't: в нём слышно сожаление. Добавьте причину или sorry — и отказ звучит вежливо.",
    "그냥 I can't라고 하는 것보다 훨씬 부드러운 거절이에요. 이유나 sorry를 덧붙이면 더 정중해요."),
  N("Можно ответить коротко: I don't think I can. Чуть формальнее о будущем: I don't think I'll be able to…",
    "짧게 I don't think I can.으로 대답해도 돼요. 좀 더 격식 있게는 I don't think I'll be able to~라고 해요."),
 ],
 "quiz": [
  BUILD("Боюсь, сегодня не получится прийти.","오늘 밤엔 못 갈 것 같아요.","I don't think I can make it tonight.",["can't","won't","making"]),
  PICK("Как вежливо сказать «Вряд ли успею к пятнице»?","'금요일까지 못 끝낼 것 같아요'를 자연스럽게 말하면?",
       "I don't think I can finish by Friday.","I think I can't finish by Friday.",
       "В английском отрицание обычно ставят в think.",
       "영어에서는 보통 think 쪽을 부정해요."),
 ],
}

L[50] = {
 "key": ["don't know if"],
 "meaning": N("I don't know if + предложение — «не знаю, …ли». Выражаем сомнение: не уверены в факте, в решении или в том, получится ли. После if идёт обычный порядок слов, как в утверждении: I don't know if he's coming, а не if is he coming.",
   "I don't know if + 문장은 '~인지 모르겠어요', '~할지 모르겠어요'라는 뜻이에요. 사실이나 결정, 가능성에 대해 확신이 없을 때 씁니다. if 뒤에는 의문문 어순이 아니라 평서문 어순(주어 + 동사)이 와요."),
 "work": [
  E("I don't know if the distributor got our quote.","Не знаю, получил ли дистрибьютор наше КП.","대리점이 우리 견적서를 받았는지 모르겠어요."),
  E("I don't know if the registration will be ready by March.","Не знаю, будет ли регистрация готова к марту.","등록증이 3월까지 나올지 모르겠어요."),
  E("I don't know if the hospital can pay in advance.","Не знаю, сможет ли больница заплатить авансом.","병원에서 선금을 낼 수 있을지 모르겠어요."),
  E("I don't know if the detector has cleared customs yet.","Не знаю, прошёл ли уже детектор таможню.","디텍터가 통관됐는지 아직 모르겠어요."),
 ],
 "life": [
  E("I don't know if it's going to rain today.","Не знаю, будет ли сегодня дождь.","오늘 비가 올지 모르겠네."),
  E("I don't know if the kids will like this.","Не знаю, понравится ли это детям.","애들이 이거 좋아할지 모르겠어."),
  E("I don't know if I locked the front door.","Не помню, запер ли я входную дверь.","현관문 잠갔는지 모르겠네."),
  E("I don't know if that restaurant is open on Mondays.","Не знаю, работает ли тот ресторан по понедельникам.","그 식당 월요일에 문 여는지 모르겠어."),
 ],
 "dialogue": [
  D("A","Is Mark joining us for the site visit?","Марк поедет с нами на объект?","마크도 현장 방문에 같이 가요?"),
  D("B","I don't know if he's back from Lima yet.","Не знаю, вернулся ли он уже из Лимы.","리마에서 벌써 돌아왔는지 모르겠어요."),
  D("A","Can you check? We need someone to explain the software.","Можешь уточнить? Нам нужен человек, который объяснит софт.","확인해 줄래요? 소프트웨어 설명할 사람이 필요해서요."),
  D("B","Sure, but I don't know if he'll pick up.","Конечно, но не знаю, возьмёт ли он трубку.","그럴게요, 근데 전화를 받을지 모르겠네요.", True),
 ],
 "notes": [
  N("if здесь = whether. Whether звучит чуть формальнее и часто идёт с or not: I don't know whether or not to go.",
    "여기서 if는 whether와 같은 뜻이에요. whether는 조금 더 격식 있고 or not과 자주 같이 써요."),
  N("Порядок слов как в утверждении: I don't know if she is busy — верно, I don't know if is she busy — ошибка.",
    "if 뒤에는 평서문 어순을 써요. I don't know if is she busy는 틀린 문장이에요."),
  N("Будущее после такого if ставится как обычно: I don't know if he will come. Это не условное «если», поэтому will можно.",
    "'~인지'라는 뜻의 if 뒤에는 미래 will을 그대로 써도 돼요. '만약 ~라면'의 if와는 달라요."),
 ],
 "quiz": [
  BUILD("Не знаю, придёт ли он.","걔가 올지 모르겠어.","I don't know if he's coming.",["is","does","what"]),
  PICK("Что верно?","어느 쪽이 맞을까요?",
       "I don't know if they're open today.","I don't know if are they open today.",
       "После if — прямой порядок слов: подлежащее, потом глагол.",
       "if 뒤에는 '주어 + 동사' 순서로 써요."),
 ],
}

L[51] = {
 "key": ["too late to"],
 "meaning": N("It's too late to + глагол — «уже поздно…», «слишком поздно, чтобы…». Говорим, что момент упущен — по времени суток или по ситуации. too здесь значит «слишком» с отрицательным оттенком. Обратная мысль — It's never too late to… («никогда не поздно»).",
   "It's too late to + 동사원형은 '~하기엔 너무 늦었어요'라는 뜻이에요. 시간이 늦었거나 이미 기회를 놓쳤을 때 씁니다. too는 '너무 ~해서 안 된다'는 부정적인 뉘앙스를 담고 있어요. 반대로 '~하기에 늦은 때란 없다'는 It's never too late to~라고 해요."),
 "work": [
  E("It's too late to change the shipping address now.","Менять адрес доставки уже поздно.","이제 와서 배송지 바꾸기엔 너무 늦었어요."),
  E("It's too late to call the hospital in Tashkent today.","Звонить сегодня в больницу в Ташкенте уже поздно.","오늘 타슈켄트 병원에 전화하기엔 너무 늦었어요."),
  E("Is it too late to add one more unit to the order?","Ещё не поздно добавить в заказ одну единицу?","주문에 한 대 더 추가하기엔 너무 늦었나요?"),
  E("It's too late to submit documents for this tender.","Подавать документы на этот тендер уже поздно.","이번 입찰에 서류 내기엔 너무 늦었어요."),
 ],
 "life": [
  E("It's too late to drink coffee now.","Кофе пить уже поздновато.","지금 커피 마시기엔 너무 늦었어."),
  E("It's never too late to learn Japanese.","Учить японский никогда не поздно.","일본어 배우기에 너무 늦은 때란 없어요."),
  E("It's too late to cook, so let's order in.","Готовить уже поздно, давай закажем еду.","요리하기엔 너무 늦었으니까 배달시키자."),
  E("Is it too late to get tickets for Saturday?","Не поздно ещё взять билеты на субботу?","토요일 표 사기엔 너무 늦었나?"),
 ],
 "dialogue": [
  D("A","Should we call the hotel and ask for a late checkout?","Может, позвоним в отель и попросим поздний выезд?","호텔에 전화해서 레이트 체크아웃 요청할까요?"),
  D("B","It's almost midnight. It's too late to call now.","Почти полночь. Звонить уже поздно.","거의 자정이에요. 지금 전화하기엔 너무 늦었어요."),
  D("A","Hmm. Maybe we can ask at breakfast.","Хм. Может, спросим за завтраком.","음, 아침 먹을 때 물어봐도 되겠네요."),
  D("B","Good idea. It won't be too late to ask then.","Хорошая мысль. Тогда спросить будет ещё не поздно.","좋아요. 그때 물어봐도 안 늦을 거예요.", True),
 ],
 "notes": [
  N("Не путайте too и very: It's very late — «очень поздно» (просто факт), It's too late to… — «так поздно, что уже нельзя».",
    "very late는 그냥 '아주 늦다'는 사실이고, too late to~는 '너무 늦어서 ~할 수 없다'는 뜻이에요."),
  N("Можно уточнить, для кого поздно: It's too late for me to start over. — for + человек перед to.",
    "누구에게 늦었는지 말하려면 to 앞에 for + 사람을 넣어요. It's too late for me to start over처럼요."),
  N("Вопрос Is it too late to…? — вежливый способ узнать, можно ли ещё что-то сделать: Is it too late to change my order?",
    "Is it too late to~?는 '지금 ~해도 될까요?'라고 정중하게 묻는 표현으로도 유용해요."),
 ],
 "quiz": [
  BUILD("Отменять бронь уже поздно.","예약 취소하기엔 너무 늦었어요.","It's too late to cancel the reservation.",["very","canceling","for"]),
  PICK("«Звонить уже поздно» — что естественно?","'전화하기엔 너무 늦었어'는?",
       "It's too late to call.","It's very late to call.",
       "«Слишком поздно, чтобы…» — это too late to; very просто усиливает.",
       "'~하기엔 너무 늦었다'는 too late to로 말해요. very는 단순히 강조만 해요."),
 ],
}

L[52] = {
 "key": ["feel like"],
 "meaning": N("I don't feel like + -ing — «что-то не хочется…», «нет настроения…». Это не принципиальный отказ, а сиюминутное настроение: лень, усталость, просто не тянет. После feel like идёт глагол с -ing или существительное: I don't feel like pizza.",
   "I don't feel like + -ing는 '왠지 ~하고 싶지 않아', '~할 기분이 아니야'라는 뜻이에요. 딱히 이유가 있다기보다 지금 기분이나 컨디션 때문에 내키지 않을 때 써요. feel like 뒤에는 동사의 -ing형이나 명사가 오고, to부정사는 쓰지 않아요."),
 "work": [
  E("I don't feel like going over the numbers again today.","Что-то нет настроения сегодня опять разбирать цифры.","오늘은 숫자 또 들여다보고 싶지 않네요."),
  E("I don't feel like flying out again so soon.","Что-то не хочется так скоро опять лететь.","이렇게 금방 또 출장 가고 싶진 않네요."),
  E("Honestly, I don't feel like writing the weekly report.","Честно, совсем не хочется писать недельный отчёт.","솔직히 주간보고 쓰기 싫네요."),
  E("I don't feel like going to the dinner with the dealers tonight.","Что-то не хочется идти сегодня на ужин с дилерами.","오늘 딜러들이랑 저녁 먹으러 가기 싫네요."),
 ],
 "life": [
  E("I don't feel like cooking tonight.","Сегодня что-то не хочется готовить.","오늘은 요리하기 싫다."),
  E("I don't feel like going to the gym today.","Сегодня совсем не тянет в спортзал.","오늘은 헬스장 가기 싫어."),
  E("Do you feel like Korean barbecue tonight?","Хочешь сегодня корейского барбекю?","오늘 고기 먹을래?"),
  E("I don't feel like getting out of bed this morning.","Сегодня утром совсем не хочется вставать.","오늘 아침은 침대에서 나오기 싫다."),
 ],
 "dialogue": [
  D("A","Do you want to check out the night market?","Хочешь сходить на ночной рынок?","야시장 구경 갈래?"),
  D("B","Honestly, I don't feel like going anywhere.","Честно, никуда не хочется идти.","솔직히 아무 데도 가기 싫어."),
  D("A","Long day at the trade show, huh?","Тяжёлый день на выставке, да?","전시회에서 힘든 하루였구나?"),
  D("B","Yeah. I don't feel like doing anything but sleeping.","Ага. Ничего не хочется, только спать.","응. 자는 거 말고는 아무것도 하기 싫어.", True),
 ],
 "notes": [
  N("Ошибка: I don't feel like to go. После feel like — только -ing или существительное.",
    "feel like 뒤에 to부정사를 쓰는 실수가 많아요. 반드시 -ing나 명사를 써요."),
  N("Сравните: I don't want to… — просто «не хочу», I don't feel like… — «нет настроения», мягче и про текущий момент.",
    "I don't want to~는 단순히 '원하지 않는다', I don't feel like~는 '지금 그럴 기분이 아니다'로 더 부드럽고 순간적인 감정이에요."),
  N("Утвердительная форма удобна для предложений: Do you feel like Chinese food? — «Хочешь китайской еды?»",
    "긍정형으로 Do you feel like Chinese food?처럼 물으면 '중국 음식 당겨?'라는 가벼운 제안이 돼요."),
 ],
 "quiz": [
  BUILD("Сегодня что-то не хочется готовить.","오늘 저녁은 요리하기 싫어.","I don't feel like cooking tonight.",["cook","want","to"]),
  PICK("Что верно?","어느 쪽이 맞을까요?",
       "I don't feel like going out.","I don't feel like to go out.",
       "После feel like — форма на -ing.",
       "feel like 뒤에는 -ing형을 써요."),
 ],
}

L[53] = {
 "key": ["supposed to"],
 "meaning": N("Am I supposed to + глагол? — «мне нужно…?», «так положено…?». Так уточняют правило, ожидания или инструкцию: как здесь принято, чего от меня ждут. be supposed to — не жёсткое «обязан», а «так положено, так договорились». С недоумением: What am I supposed to do? — «И что мне теперь делать?»",
   "Am I supposed to + 동사원형?은 '제가 ~해야 하는 거예요?'라는 뜻이에요. 규칙이나 관례, 상대의 기대를 확인할 때 씁니다. be supposed to는 '원래 그렇게 하기로 되어 있다'는 의미라서 must처럼 강한 의무와는 달라요. What am I supposed to do?처럼 쓰면 '그럼 나보고 어쩌라고?' 하는 당혹감도 표현할 수 있어요."),
 "work": [
  E("Am I supposed to sign this, or is it the director?","Это мне подписывать или директору?","이거 제가 서명해야 하는 거예요, 아니면 이사님이요?"),
  E("Am I supposed to include shipping in the quote?","Мне нужно включать доставку в КП?","견적에 운송비도 포함해야 하는 거예요?"),
  E("Are we supposed to wear lead aprons during the demo?","Нам положено надевать просвинцованные фартуки во время демо?","시연할 때 납 앞치마 입어야 하는 거예요?"),
  E("The shipment was supposed to arrive last Monday.","Груз должен был прийти ещё в прошлый понедельник.","화물이 지난 월요일에 도착했어야 했는데요."),
 ],
 "life": [
  E("Am I supposed to tip here?","Здесь принято оставлять чаевые?","여기 팁 줘야 하는 거야?"),
  E("Am I supposed to take off my shoes?","Мне нужно разуваться?","신발 벗어야 하는 거예요?"),
  E("What am I supposed to bring to the school picnic?","А что мне нужно принести на школьный пикник?","학교 소풍에 뭘 가져가야 하는 거야?"),
  E("Wait, am I supposed to pick up the kids today?","Стоп, это мне сегодня забирать детей?","잠깐, 오늘 내가 애들 데리러 가야 하는 거야?"),
 ],
 "dialogue": [
  D("A","Welcome! Here's your visitor badge.","Добро пожаловать! Вот ваш пропуск.","환영합니다! 방문증 여기 있어요."),
  D("B","Thanks. Am I supposed to wear it the whole time?","Спасибо. Его нужно носить всё время?","감사합니다. 계속 차고 있어야 하는 거예요?"),
  D("A","Yes, please. And sign in at the front desk.","Да, пожалуйста. И отметьтесь на ресепшене.","네, 그리고 안내 데스크에서 서명해 주세요."),
  D("B","Sure. Am I supposed to wait there for Dr. Kim?","Конечно. Мне ждать доктора Кима там?","알겠습니다. 거기서 김 박사님을 기다려야 하는 거죠?", True),
 ],
 "notes": [
  N("Сравните: Do I have to…? — «я обязан?» (есть ли необходимость), Am I supposed to…? — «так положено? так ждут?» (правило, договорённость).",
    "Do I have to~?는 '꼭 해야 하나요?'라는 필요성을, Am I supposed to~?는 '원래 그렇게 하는 건가요?'라는 규칙·관례를 묻는 느낌이에요."),
  N("В прошедшем — was supposed to: «должен был, но…». I was supposed to fly today, but the flight was canceled.",
    "과거형 was supposed to는 '~하기로 되어 있었는데 (안 됐다)'는 뜻이에요."),
  N("В речи d почти не слышно: supposed to звучит как «сапоус-ту». Но писать нужно supposed, а не suppose.",
    "발음할 때 d 소리가 거의 안 들려서 '서포우스 투'처럼 들려요. 그래도 철자는 supposed로 써야 해요."),
 ],
 "quiz": [
  BUILD("Мне нужно что-нибудь принести?","뭐 가져가야 하는 거예요?","Am I supposed to bring anything?",["suppose","do","must"]),
  PICK("Как спросить «Мне надо снять обувь?»","'신발 벗어야 하는 거예요?'는?",
       "Am I supposed to take off my shoes?","Am I suppose to take off my shoes?",
       "Нужна форма supposed с -d, даже если её почти не слышно.",
       "d 소리가 잘 안 들려도 supposed로 써야 해요."),
 ],
}

L[54] = {
 "key": ["can't", "anymore"],
 "meaning": N("I can't + глагол + anymore — «я больше не могу…». Говорим, что терпение, силы или возможность закончились: раньше могли, а теперь нет. anymore ставится в конце фразы и употребляется только с отрицанием или в вопросе.",
   "I can't + 동사원형 + anymore는 '더는 ~ 못 하겠어요'라는 뜻이에요. 예전엔 가능했지만 이제 인내심이나 체력, 상황이 한계에 다다랐을 때 씁니다. anymore는 문장 끝에 오고 부정문과 함께 써요."),
 "work": [
  E("We can't hold this price anymore.","Мы больше не можем держать эту цену.","이 가격은 더는 유지 못 해요."),
  E("I can't keep chasing them for payment anymore.","Я больше не могу бегать за ними из-за оплаты.","결제 때문에 그쪽 더는 쫓아다니지 못하겠어요."),
  E("We can't offer free shipping anymore.","Бесплатную доставку мы больше предлагать не можем.","이제 무료 배송은 더 이상 못 해 드려요."),
  E("I can't do calls at midnight anymore.","Я больше не могу созваниваться в полночь.","자정에 하는 통화는 이제 더는 못 하겠어요."),
 ],
 "life": [
  E("I can't eat spicy food anymore.","Я больше не могу есть острое.","이제 매운 거 더는 못 먹겠어."),
  E("I can't stay up late anymore.","Я больше не могу засиживаться допоздна.","이제 늦게까지 못 버티겠어."),
  E("I can't fit into these jeans anymore.","Эти джинсы на меня больше не налезают.","이 청바지 이제 안 들어가."),
  E("I can't drink coffee at night anymore.","Вечером кофе мне больше нельзя — не усну.","이제 밤에는 커피 못 마셔."),
 ],
 "dialogue": [
  D("A","You look exhausted. Are you okay?","Ты выглядишь вымотанным. Всё нормально?","엄청 피곤해 보여. 괜찮아?"),
  D("B","Not really. I can't sleep on planes anymore.","Не очень. В самолётах больше не могу спать.","별로. 이제 비행기에서 잠을 못 자겠어."),
  D("A","That's rough. How many trips this month?","Тяжело. Сколько поездок в этом месяце?","힘들겠다. 이번 달에 출장 몇 번 갔어?"),
  D("B","Four. I can't keep up this pace anymore.","Четыре. В таком темпе я больше не могу.","네 번. 이 속도로는 더는 못 하겠어.", True),
 ],
 "notes": [
  N("anymore — только в отрицаниях и вопросах. В утверждении «теперь» — now или these days: I drink tea now, а не I drink tea anymore.",
    "anymore는 부정문이나 의문문에만 써요. 긍정문에서 '요즘은'이라고 할 때는 now나 these days를 써요."),
  N("Сравните: not anymore — «раньше было, теперь нет»; not yet — «ещё нет, но будет». I can't drive anymore ≠ I can't drive yet.",
    "not anymore는 '예전엔 했지만 이제는 아니다', not yet은 '아직은 아니지만 앞으로 할 것이다'예요. 의미가 반대예요."),
  N("Вариант no longer — формальнее и стоит перед глаголом: We can no longer offer this price. Удобно в деловых письмах.",
    "no longer는 더 격식 있는 표현으로 동사 앞에 와요. We can no longer offer this price처럼 비즈니스 메일에서 유용해요."),
 ],
 "quiz": [
  BUILD("Я больше так не могу.","더는 이렇게 못 하겠어.","I can't do this anymore.",["yet","longer","still"]),
  PICK("Где стоит anymore?","anymore는 어디에 올까요?",
       "I can't eat anymore.","I anymore can't eat.",
       "anymore ставится в конец фразы.",
       "anymore는 문장 끝에 와요."),
 ],
}

L[55] = {
 "key": ["love the"],
 "meaning": N("I love the + существительное — «мне так нравится…», «обожаю этот…». Восхищаемся конкретной вещью или её чертой: видом, атмосферой, дизайном. The указывает, что предмет перед глазами или понятен из контекста. В разговорном английском love — частое и не такое «громкое» слово, примерно как «очень нравится».",
   "I love the + 명사는 '~이 너무 좋아요', '~ 정말 마음에 들어요'라는 뜻이에요. 눈앞에 있거나 서로 알고 있는 특정한 대상을 칭찬할 때 써서 the를 붙입니다. 영어에서 love는 생각보다 가볍게 쓰는 말이라 '진짜 좋다' 정도의 느낌이에요."),
 "work": [
  E("I love the new detector design.","Мне очень нравится новый дизайн детектора.","새 디텍터 디자인 너무 좋아요."),
  E("I love the view from the check-up center.","Мне очень нравится вид из чекап-центра.","검진센터에서 보이는 전망이 너무 좋아요."),
  E("I love the idea of a joint booth at the expo.","Мне очень нравится идея общего стенда на выставке.","전시회 공동 부스 아이디어 너무 좋네요."),
  E("I love the image quality on this mobile X-ray.","Мне очень нравится качество снимков на этом мобильном рентгене.","이 이동형 엑스레이 화질 너무 좋아요."),
 ],
 "life": [
  E("I love the smell of fresh bread.","Обожаю запах свежего хлеба.","갓 구운 빵 냄새 너무 좋다."),
  E("I love the weather this time of year.","Обожаю погоду в это время года.","이맘때 날씨 너무 좋아."),
  E("I love the color of your jacket.","Мне очень нравится цвет твоей куртки.","재킷 색깔 너무 예쁘다."),
  E("I love the hot springs in Hakone.","Обожаю горячие источники в Хаконе.","하코네 온천 너무 좋아."),
 ],
 "dialogue": [
  D("A","So, what do you think of the new office?","Ну, как тебе новый офис?","새 사무실 어때요?"),
  D("B","I love the big windows. So much light!","Обожаю большие окна. Столько света!","큰 창문이 너무 좋아요. 빛이 엄청 들어와요!"),
  D("A","Right? And the coffee machine is way better.","Скажи? И кофемашина куда лучше.","그렇죠? 커피 머신도 훨씬 좋아요."),
  D("B","Yeah, I love the location too. It's close to the station.","Да, и расположение мне тоже очень нравится. Близко к станции.","네, 위치도 너무 좋아요. 역이랑 가깝잖아요.", True),
 ],
 "notes": [
  N("I love the… — про конкретную вещь; без артикля и во множественном числе — про всё вообще: I love dogs (собак вообще) и I love the dog (эту собаку).",
    "I love the~는 특정한 대상, 관사 없이 I love dogs라고 하면 '개라는 동물 전체'를 좋아한다는 뜻이에요."),
  N("Удобная формула комплимента: I love the + деталь — I love the color, I love the idea. Звучит теплее, чем It's nice.",
    "칭찬할 때 I love the color, I love the idea처럼 쓰면 It's nice보다 훨씬 따뜻하게 들려요."),
  N("I'm loving the view — разговорно, почти рекламно. Стандартный вариант — I love the view.",
    "I'm loving the view는 광고나 아주 캐주얼한 말투예요. 기본적으로는 I love the view라고 해요."),
 ],
 "quiz": [
  BUILD("Обожаю вид отсюда.","여기서 보는 경치 너무 좋다.","I love the view from here.",["a","loving","at"]),
  PICK("Хвалим вид из окна — что естественно?","눈앞의 경치를 칭찬할 때는?",
       "I love the view.","I love view.",
       "Перед конкретным, известным предметом нужен артикль the.",
       "특정한 대상 앞에는 the를 붙여요."),
 ],
}

L[56] = {
 "key": ["love how"],
 "meaning": N("I love how + предложение — «мне так нравится, что…», «обожаю, как…». Хвалим не сам предмет, а то, как что-то происходит или устроено. После how — обычное предложение: подлежащее + глагол. Часто звучит и с иронией: I love how you always leave the dishes for me.",
   "I love how + 문장은 '~해서 너무 좋아요', '~하는 게 정말 좋아요'라는 뜻이에요. 대상 자체보다 그 사람이나 물건이 어떤 식으로 행동하거나 작동하는지를 칭찬할 때 써요. how 뒤에는 '주어 + 동사' 문장이 와요. 반어적으로 쓰면 '참 잘~하네'라는 비꼬는 말이 되기도 해요."),
 "work": [
  E("I love how fast this detector boots up.","Мне очень нравится, как быстро загружается этот детектор.","이 디텍터 부팅이 엄청 빨라서 너무 좋아요."),
  E("I love how our distributor handles all the paperwork.","Мне очень нравится, как наш дистрибьютор ведёт все документы.","우리 대리점이 서류 처리를 다 알아서 해 줘서 너무 좋아요."),
  E("I love how quickly the radiographers picked it up.","Мне очень нравится, как быстро рентгенлаборанты всё освоили.","방사선사들이 금방 익혀서 너무 좋네요."),
  E("I love how they always pay right on time.","Мне так нравится, что они всегда платят вовремя.","그쪽은 항상 제때 결제해 줘서 너무 좋아요."),
 ],
 "life": [
  E("I love how quiet the city is on Sunday mornings.","Обожаю, как тихо в городе по воскресеньям утром.","일요일 아침엔 도시가 조용해서 너무 좋아."),
  E("I love how my daughter laughs at my bad jokes.","Обожаю, как дочка смеётся над моими дурацкими шутками.","내 썰렁한 농담에도 딸이 웃어 줘서 너무 좋아."),
  E("I love how clean the trains are in Japan.","Мне так нравится, какие чистые в Японии поезда.","일본은 기차가 깨끗해서 너무 좋아."),
  E("I love how you put the empty milk carton back in the fridge.","Обожаю, как ты ставишь пустой пакет из-под молока обратно в холодильник.","빈 우유 통을 냉장고에 도로 넣어 두다니, 아주 고맙다."),
 ],
 "dialogue": [
  D("A","This is my first time in Istanbul. It's amazing.","Я в Стамбуле впервые. Это потрясающе.","이스탄불은 처음인데 정말 멋지네요."),
  D("B","I know. I love how old and new are mixed together.","Да. Обожаю, как тут смешаны старое и новое.","그렇죠. 옛것과 새것이 섞여 있어서 너무 좋아요."),
  D("A","And the food is incredible.","А еда невероятная.","음식도 끝내줘요."),
  D("B","Totally. I love how every meal comes with fresh bread.","Точно. Обожаю, что к каждой еде подают свежий хлеб.","완전요. 식사마다 갓 구운 빵이 나와서 너무 좋아요.", True),
 ],
 "notes": [
  N("I love the… + существительное, I love how… + предложение. Сравните: I love the design и I love how it's designed.",
    "I love the~ 뒤에는 명사, I love how~ 뒤에는 문장이 와요. I love the design과 I love how it's designed를 비교해 보세요."),
  N("Частая ирония: I love how you never call me back. Понять, что это упрёк, можно только по интонации и контексту.",
    "I love how you never call me back처럼 반어적으로 '참 대단하다'는 불평을 하기도 해요. 억양과 상황으로 구분해요."),
  N("Похожий вариант — I love the way…: I love the way you smile. По смыслу почти то же самое.",
    "I love the way~도 거의 같은 뜻이에요. I love the way you smile처럼 써요."),
 ],
 "quiz": [
  BUILD("Мне так нравится, как здесь тихо.","여기 조용해서 너무 좋아요.","I love how quiet it is here.",["what","so","the"]),
  PICK("Что звучит правильно?","어느 쪽이 맞을까요?",
       "I love how quiet it is here.","I love how is it quiet here.",
       "После how — прямой порядок слов: it is.",
       "how 뒤에는 '주어 + 동사' 순서로 써요."),
 ],
}

L[57] = {
 "key": ["new favorite"],
 "meaning": N("my new favorite (+ существительное) — «мой новый любимый…», «моё новое открытие». Так говорят о том, что недавно попробовали и сразу полюбили: кафе, сериал, блюдо, приложение. favorite может быть и существительным: This is my new favorite. Американское написание — favorite, британское — favourite.",
   "my new favorite은 '요즘 내 최애', '새로 꽂힌 거'라는 뜻이에요. 최근에 알게 돼서 푹 빠진 음식, 가게, 드라마, 노래 등을 말할 때 씁니다. favorite은 형용사(my new favorite song)로도, 명사(This is my new favorite)로도 쓸 수 있어요. 미국식 철자는 favorite, 영국식은 favourite이에요."),
 "work": [
  E("This mobile X-ray is my new favorite thing to demo.","Этот мобильный рентген — мой новый любимчик на демонстрациях.","이 이동형 엑스레이가 요즘 제 최애 시연 제품이에요."),
  E("The café next to the check-up center is my new favorite.","Кафе рядом с чекап-центром — моё новое любимое место.","검진센터 옆 카페가 요즘 제 최애예요."),
  E("This translation app is my new favorite tool for meetings.","Это приложение-переводчик — мой новый любимый помощник на встречах.","이 번역 앱이 요즘 미팅할 때 제 최애 도구예요."),
  E("Lima might be my new favorite city for business trips.","Лима, пожалуй, мой новый любимый город для командировок.","리마가 요즘 출장지 중에 제 최애 도시인 것 같아요."),
 ],
 "life": [
  E("This hiking trail is my new favorite.","Эта тропа — моё новое любимое место для походов.","이 등산로가 요즘 내 최애야."),
  E("Kimchi fried rice is my son's new favorite food.","Жареный рис с кимчи — новая любимая еда моего сына.","김치볶음밥이 요즘 우리 아들 최애 음식이야."),
  E("This show is my new favorite.","Этот сериал — моё новое любимое.","이 드라마가 요즘 내 최애야."),
  E("Fukuoka is my new favorite place in Japan.","Фукуока — моё новое любимое место в Японии.","후쿠오카가 요즘 일본에서 내 최애 여행지야."),
 ],
 "dialogue": [
  D("A","Where did you get that coffee? It smells amazing.","Где ты взял этот кофе? Пахнет потрясающе.","그 커피 어디서 샀어? 냄새 진짜 좋다."),
  D("B","From the little place downstairs. It's my new favorite.","В маленькой кофейне внизу. Моя новая любимая.","아래층 작은 카페에서. 요즘 내 최애야."),
  D("A","Really? Better than the one by the station?","Правда? Лучше той, что у станции?","진짜? 역 앞에 있는 데보다 나아?"),
  D("B","Way better. Their oat latte is my new favorite drink.","Гораздо лучше. Их овсяный латте — мой новый любимый напиток.","훨씬 나아. 거기 오트 라테가 요즘 내 최애 음료야.", True),
 ],
 "notes": [
  N("favorite не нужно усиливать: my most favorite — ошибка или детская речь, ведь favorite уже значит «самый любимый».",
    "favorite 자체가 '가장 좋아하는'이라는 뜻이라 my most favorite이라고 하지 않아요."),
  N("Без new — просто любимое: my favorite movie. С new подчёркиваем, что это недавнее увлечение.",
    "new 없이 my favorite movie라고 하면 그냥 '제일 좋아하는 영화', new를 넣으면 '최근에 새로 빠진 것'이 돼요."),
  N("Похожие разговорные фразы: I'm obsessed with… — «я помешан на…», I'm really into… — «я сейчас увлекаюсь…».",
    "비슷한 표현으로 I'm obsessed with~(~에 푹 빠졌어), I'm really into~(요즘 ~에 빠져 있어)도 자주 써요."),
 ],
 "quiz": [
  BUILD("Это моя новая любимая кофейня.","여기가 요즘 내 최애 카페야.","This is my new favorite coffee shop.",["most","the","favorites"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "This is my new favorite song.","This is my most new favorite song.",
       "favorite уже означает «самый любимый», most не нужен.",
       "favorite에 이미 '가장'의 뜻이 있어서 most를 쓰지 않아요."),
 ],
}

L[58] = {
 "key": ["looking forward to", "look forward to"],
 "meaning": N("look forward to + существительное или -ing — «с нетерпением жду…». Здесь to — предлог, поэтому после него идёт -ing: look forward to seeing you, а не to see you. I'm looking forward to… — тёплое разговорное, I look forward to… — официальнее, типично для концовки письма.",
   "look forward to는 '~가 기대돼요', '~을 고대하고 있어요'라는 뜻이에요. 여기서 to는 전치사라서 뒤에 명사나 -ing가 와요. 그래서 to see가 아니라 to seeing이라고 해요. I'm looking forward to~는 친근하게, I look forward to~는 좀 더 격식 있게 들려서 메일 마무리에 자주 써요."),
 "work": [
  E("We look forward to your feedback on the quote.","Ждём вашего отзыва по КП.","견적서에 대한 의견 기다리겠습니다."),
  E("I'm looking forward to visiting the check-up center next month.","С нетерпением жду поездки в чекап-центр в следующем месяце.","다음 달에 검진센터 방문하는 게 기대돼요."),
  E("I'm not looking forward to the budget meeting tomorrow.","Завтрашнее совещание по бюджету меня совсем не радует.","내일 예산 회의는 별로 기대가 안 되네요."),
  E("We look forward to working with you in Brazil.","Будем рады сотрудничеству с вами в Бразилии.","브라질에서 함께 일하게 되기를 기대합니다."),
 ],
 "life": [
  E("I'm looking forward to the long weekend.","Жду не дождусь длинных выходных.","연휴가 너무 기대돼."),
  E("The kids are looking forward to the trip to Tokyo.","Дети очень ждут поездки в Токио.","애들이 도쿄 여행을 엄청 기대하고 있어."),
  E("I'm looking forward to sleeping in on Saturday.","Жду не дождусь субботы, чтобы выспаться.","토요일에 늦잠 잘 생각에 벌써 기대돼."),
  E("I'm really looking forward to your barbecue.","Очень жду твоего барбекю.","너희 집 바비큐 파티 너무 기대된다."),
 ],
 "dialogue": [
  D("A","So you're finally going to Peru next month?","Значит, в следующем месяце наконец едешь в Перу?","다음 달에 드디어 페루 가는 거예요?"),
  D("B","Yes! I'm looking forward to meeting the new distributor.","Да! Очень жду встречи с новым дистрибьютором.","네! 새 대리점 분들 만나는 게 기대돼요."),
  D("A","And maybe some sightseeing?","А может, и достопримечательности посмотришь?","관광도 좀 하고요?"),
  D("B","Definitely. I'm looking forward to seeing Machu Picchu.","Обязательно. Очень хочу увидеть Мачу-Пикчу.","그럼요. 마추픽추 보는 게 정말 기대돼요.", True),
 ],
 "notes": [
  N("Главная ошибка: I'm looking forward to see you. to здесь предлог, поэтому только -ing: to seeing you.",
    "가장 흔한 실수는 to see예요. 여기서 to는 전치사라서 반드시 to seeing처럼 -ing를 써요."),
  N("В письме клиенту: I look forward to your reply / to hearing from you — вежливо и профессионально. Другу лучше: Can't wait to see you!",
    "고객에게 보내는 메일에는 I look forward to hearing from you가 정중해요. 친구에게는 Can't wait to see you!가 더 자연스러워요."),
  N("Отрицание удобно для мягкой жалобы: I'm not looking forward to the meeting — «встреча меня не радует».",
    "부정형 I'm not looking forward to~는 '~가 별로 반갑지 않아'라는 가벼운 푸념으로 써요."),
 ],
 "quiz": [
  BUILD("С нетерпением жду встречи с тобой.","만나는 거 기대하고 있을게.","I'm looking forward to seeing you.",["see","for","wait"]),
  PICK("Как закончить письмо клиенту?","고객 메일을 마무리할 때는?",
       "I look forward to hearing from you.","I look forward to hear from you.",
       "to здесь предлог — после него нужна форма -ing.",
       "여기서 to는 전치사라서 -ing형이 와야 해요."),
 ],
}

L[59] = {
 "key": ["can't wait"],
 "meaning": N("I can't wait to + глагол — «жду не дождусь…», «скорее бы…». Эмоциональнее и разговорнее, чем look forward to. После to — начальная форма глагола (to see), а с существительным нужен for: I can't wait for the weekend.",
   "I can't wait to + 동사원형은 '빨리 ~하고 싶어요', '~하는 게 너무 기다려져요'라는 뜻이에요. look forward to보다 감정이 더 들어간 캐주얼한 표현이에요. 여기서는 to 뒤에 동사원형을 쓰고, 명사가 올 때는 I can't wait for the weekend처럼 for를 써요."),
 "work": [
  E("I can't wait to see the first images from the new system.","Скорее бы увидеть первые снимки с новой системы.","새 장비로 찍은 첫 영상 빨리 보고 싶어요."),
  E("I can't wait to tell the team we won the tender.","Не терпится сказать команде, что мы выиграли тендер.","입찰 따낸 거 팀원들한테 빨리 말하고 싶어요."),
  E("I can't wait for this trade show to be over.","Скорее бы закончилась эта выставка.","이 전시회 빨리 끝났으면 좋겠어요."),
  E("I can't wait to get back to Seoul.","Скорее бы вернуться в Сеул.","빨리 서울에 돌아가고 싶어요."),
 ],
 "life": [
  E("I can't wait for the weekend.","Скорее бы выходные.","빨리 주말이었으면 좋겠다."),
  E("I can't wait to see the kids after this trip.","Не дождусь, когда после поездки увижу детей.","이번 출장 끝나면 애들 빨리 보고 싶다."),
  E("I can't wait to try that sushi place in Osaka.","Не терпится сходить в ту суши-закусочную в Осаке.","오사카 그 초밥집 빨리 가 보고 싶다."),
  E("I can't wait to sleep in my own bed tonight.","Скорее бы сегодня лечь в свою кровать.","오늘 밤엔 빨리 내 침대에서 자고 싶다."),
 ],
 "dialogue": [
  D("A","How long until your vacation?","Сколько осталось до отпуска?","휴가까지 얼마나 남았어요?"),
  D("B","Just one more week. I can't wait!","Всего неделя. Жду не дождусь!","딱 일주일이요. 너무 기다려져요!"),
  D("A","Where are you going?","Куда едешь?","어디 가요?"),
  D("B","Bali. I can't wait to lie on the beach and do nothing.","На Бали. Скорее бы лечь на пляже и ничего не делать.","발리요. 빨리 해변에 누워서 아무것도 안 하고 싶어요.", True),
 ],
 "notes": [
  N("can't wait to + глагол, can't wait for + существительное. Ошибка: I can't wait to the weekend.",
    "동사 앞에는 to, 명사 앞에는 for를 써요. I can't wait to the weekend는 틀려요."),
  N("Сравните с look forward to: там -ing и подходит для деловых писем; I can't wait to… — с обычным глаголом, эмоционально и по-дружески.",
    "look forward to는 -ing가 오고 비즈니스 메일에도 쓰지만, I can't wait to~는 동사원형이 오고 친근하고 감정적인 표현이에요."),
  N("В сообщениях часто опускают I: Can't wait! Иногда фраза звучит иронично: I can't wait to sit in traffic for two hours.",
    "문자에서는 I를 빼고 Can't wait!라고 많이 써요. 반어적으로 '퍽이나 기대된다'는 뜻으로 쓰기도 해요."),
 ],
 "quiz": [
  BUILD("Скорее бы домой.","빨리 집에 가고 싶다.","I can't wait to go home.",["for","going","waiting"]),
  PICK("Что верно?","어느 쪽이 맞을까요?",
       "I can't wait for the weekend.","I can't wait to the weekend.",
       "Перед существительным — for, перед глаголом — to.",
       "명사 앞에는 for, 동사 앞에는 to를 써요."),
 ],
}

L[60] = {
 "key": ["wrong with"],
 "meaning": N("What's wrong with + существительное? — «что с … не так?», «что такое с…?». Спрашиваем, почему вещь не работает или человек ведёт себя странно. Про себя: What's wrong with me? — «да что со мной такое?». Осторожно: What's wrong with you? может прозвучать грубо — «ты что, с ума сошёл?»",
   "What's wrong with + 명사?는 '~가 왜 이러지?', '~에 무슨 문제 있어?'라는 뜻이에요. 기계가 고장 났거나 누가 평소와 다르게 행동할 때 씁니다. 자신에게 What's wrong with me?라고 하면 '나 왜 이러지?'가 돼요. 단, 상대에게 What's wrong with you?라고 하면 '너 왜 그래?'라고 따지는 것처럼 들릴 수 있으니 조심하세요."),
 "work": [
  E("What's wrong with the detector? It won't connect.","Что с детектором? Не подключается.","디텍터가 왜 이러지? 연결이 안 되네요."),
  E("What's wrong with this invoice? The numbers don't match.","Что не так с этим инвойсом? Цифры не сходятся.","이 인보이스 왜 이래요? 숫자가 안 맞네요."),
  E("There's nothing wrong with the X-ray. It just needs calibration.","С рентгеном всё в порядке, его просто нужно откалибровать.","엑스레이엔 아무 문제 없어요. 캘리브레이션만 하면 돼요."),
  E("What's wrong with the customs paperwork this time?","Что на этот раз не так с таможенными документами?","이번엔 통관 서류가 또 뭐가 문제래요?"),
 ],
 "life": [
  E("What's wrong with the Wi-Fi? Nothing's loading.","Что с вайфаем? Ничего не грузится.","와이파이 왜 이러지? 아무것도 안 열리네."),
  E("What's wrong with the car? It's making a weird noise.","Что с машиной? Какой-то странный звук.","차가 왜 이러지? 이상한 소리가 나."),
  E("What's wrong with me today? I keep forgetting things.","Да что со мной сегодня? Всё забываю.","나 오늘 왜 이러지? 자꾸 뭘 까먹네."),
  E("What's wrong with the dog? He's not eating.","Что с собакой? Ничего не ест.","강아지가 왜 이러지? 밥을 안 먹네."),
 ],
 "dialogue": [
  D("A","What's wrong with the projector? The screen is blank.","Что с проектором? Экран пустой.","프로젝터 왜 이러죠? 화면이 안 나와요."),
  D("B","Hmm, maybe the cable's loose.","Хм, может, кабель отошёл.","음, 케이블이 헐거운가 봐요."),
  D("A","I already checked that. It looks fine.","Я уже проверял. Вроде всё в порядке.","그건 벌써 확인했어요. 괜찮아 보여요."),
  D("B","Then what's wrong with it? Let's try my laptop.","Тогда что с ним? Давай попробуем с моего ноутбука.","그럼 대체 뭐가 문제지? 제 노트북으로 해 봐요.", True),
 ],
 "notes": [
  N("Чтобы заботливо спросить человека о самочувствии, лучше Is everything okay? или просто What's wrong? (без with you) — так звучит мягко, а не резко.",
    "사람에게 걱정스럽게 물을 때는 Is everything okay?나 with you 없이 What's wrong?이라고 하면 부드러워요."),
  N("There's nothing wrong with… — «в … нет ничего плохого». Удобно, чтобы защитить своё решение: There's nothing wrong with asking for help.",
    "There's nothing wrong with~는 '~하는 게 뭐 어때서', '~에 아무 문제 없어'라는 뜻으로 자기 입장을 변호할 때 유용해요."),
  N("Похожее: What happened to…? — «что случилось с…?», когда речь о произошедшем событии или изменении: What happened to your car?",
    "What happened to~?는 '~에 무슨 일이 있었어?'라고 이미 일어난 사건이나 변화를 물을 때 써요."),
 ],
 "quiz": [
  BUILD("Что с моим компьютером?","내 컴퓨터 왜 이러지?","What's wrong with my computer?",["to","happened","for"]),
  PICK("Принтер не печатает. Что спросить?","프린터가 안 될 때 자연스러운 질문은?",
       "What's wrong with this printer?","What's wrong at this printer?",
       "В этом выражении нужен предлог with.",
       "이 표현에서는 전치사 with를 써요."),
 ],
}
