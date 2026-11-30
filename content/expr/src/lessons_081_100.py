# -*- coding: utf-8 -*-
from _helpers import E, D, N, BUILD, PICK
L = {}

L[81] = {
 "key": ["at least"],
 "meaning": N("At least — «зато, хотя бы, по крайней мере»: ситуация неприятная, но вы находите в ней плюс. Обычно стоит в начале фразы или после but: It's raining, but at least it's warm. Перед числом значение другое — «минимум»: at least two weeks.",
              "상황이 별로지만 그 안에서 좋은 점을 찾아낼 때 쓰는 표현이에요. 보통 문장 앞이나 but 뒤에 붙여서 '그래도 ~잖아'라는 느낌을 줘요. 숫자 앞에 오면 '최소한'이라는 뜻이 되니 구분해 두세요."),
 "work": [
  E("The shipment is late, but at least it cleared customs.","Груз опаздывает, зато таможню уже прошёл.","선적이 늦긴 했지만 그래도 통관은 끝났어요."),
  E("We lost the tender, but at least we know their price now.","Тендер мы проиграли, зато теперь знаем их цену.","입찰은 졌지만 그래도 이제 경쟁사 가격은 알게 됐어요."),
  E("The installation took all day, but at least the doctors are happy.","Установка заняла весь день, зато врачи довольны.","설치가 하루 종일 걸렸지만 그래도 의사분들이 만족해하세요."),
  E("Can you at least send me the payment schedule?","Можете хотя бы прислать график платежей?","결제 일정이라도 보내 주실 수 있어요?"),
 ],
 "life": [
  E("It's raining, but at least it's not cold.","Идёт дождь, но хоть не холодно.","비는 오지만 그래도 춥진 않네요."),
  E("The kids made a mess, but at least they ate everything.","Дети всё перепачкали, зато всё съели.","애들이 난장판을 만들긴 했는데 그래도 다 먹었어요."),
  E("I skipped the gym, but at least I walked to work.","В зал я не попал, зато дошёл до работы пешком.","헬스장은 못 갔지만 그래도 회사까지 걸어갔어요."),
  E("The ramen place was packed, but at least the line moved fast.","В раменной была толпа, зато очередь шла быстро.","라멘집이 꽉 찼는데 그래도 줄은 빨리 줄었어요."),
 ],
 "dialogue": [
  D("A","Our meeting with the hospital got canceled again.","Встречу с больницей опять отменили.","병원이랑 하기로 한 미팅이 또 취소됐어요."),
  D("B","Again? That's so annoying.","Опять? Вот досада.","또요? 진짜 짜증 나네요."),
  D("A","Yeah, but at least they apologized.","Да, но хоть извинились.","네, 그래도 사과는 하더라고요."),
  D("B","Well, at least you have a free afternoon now.","Ну, зато у тебя теперь свободна вторая половина дня.","그래도 이제 오후 시간은 비었네요.",True),
 ],
 "notes": [
  N("Не путайте at least и at last. At last — «наконец-то» о долгожданном: At last, they signed the contract!",
    "at least와 at last를 헷갈리지 마세요. at last는 '드디어'라는 뜻으로 오래 기다린 일이 이루어졌을 때 써요."),
  N("Если у собеседника серьёзная беда, сразу At least… может прозвучать как обесценивание. Сначала посочувствуйте (I'm so sorry), потом ищите плюс.",
    "상대가 큰일을 겪었을 때 바로 At least...라고 하면 가볍게 넘기는 것처럼 들릴 수 있어요. 먼저 공감한 다음에 좋은 점을 말하세요."),
  N("В просьбе at least = «хотя бы»: Can you at least text me? — минимум, которого вы ждёте.",
    "부탁할 때 at least를 넣으면 '최소한 ~라도'라는 뜻이 돼요. Can you at least text me?처럼 말해요."),
 ],
 "quiz": [
  BUILD("Зато никто не пострадал.","그래도 다친 사람은 없어요.","At least nobody got hurt.",["last","anybody"]),
  PICK("«Отель старый, зато чистый» — как сказать?","'호텔이 낡았지만 그래도 깨끗했어요'는?",
       "The hotel was old, but at least it was clean.","The hotel was old, but at last it was clean.",
       "At last значит «наконец-то», а «зато» — at least.",
       "at last는 '드디어'라는 뜻이에요. '그래도'는 at least예요."),
 ],
}

L[82] = {
 "key": ["If I'm lucky", "If we're lucky", "might"],
 "meaning": N("«Если повезёт, может, и получится»: говорите о хорошем исходе, на который надеетесь, но не уверены. После might — глагол в базовой форме без to. В части с if будущее время не ставится: If I'm lucky, а не If I'll be lucky.",
              "운이 따라 준다면 좋은 일이 생길 수도 있다고 기대할 때 써요. might 뒤에는 동사원형이 오고, '그럴 수도 있다' 정도의 낮은 확신을 나타내요. if 절에는 will을 쓰지 않으니 If I'll be lucky라고 하지 않도록 주의하세요."),
 "work": [
  E("If we're lucky, the registration certificate might come next month.","Если повезёт, регистрационное удостоверение придёт уже в следующем месяце.","잘하면 다음 달에 등록증이 나올 수도 있어요."),
  E("If I'm lucky, I might get the order before the trade show.","Если повезёт, получу заказ ещё до выставки.","잘하면 전시회 전에 오더를 받을 수도 있겠어요."),
  E("If we're lucky, customs might release the detectors by Friday.","Если повезёт, таможня выпустит детекторы к пятнице.","잘하면 금요일까지 세관에서 디텍터가 풀릴 수도 있어요."),
  E("If I'm lucky, the distributor might pay the balance this week.","Если повезёт, дистрибьютор оплатит остаток на этой неделе.","잘하면 대리점이 이번 주에 잔금을 줄 수도 있어요."),
 ],
 "life": [
  E("If I'm lucky, I might get a window seat.","Если повезёт, достанется место у окна.","잘하면 창가 자리 받을 수도 있겠네요."),
  E("If we're lucky, we might find a parking spot nearby.","Если повезёт, найдём парковку поблизости.","잘하면 근처에 주차 자리 찾을 수도 있겠어요."),
  E("If we're lucky, the cherry blossoms might still be out in Kyoto.","Если повезёт, в Киото ещё застанем сакуру.","잘하면 교토에서 아직 벚꽃을 볼 수도 있겠어요."),
  E("If I'm lucky, I might leave work early and catch my son's game.","Если повезёт, уйду с работы пораньше и успею на матч сына.","잘하면 일찍 퇴근해서 아들 경기 볼 수도 있겠어요."),
 ],
 "dialogue": [
  D("A","When are you coming back from Almaty?","Когда возвращаешься из Алматы?","알마티에서 언제 돌아와요?"),
  D("B","Friday. If I'm lucky, I might get an earlier flight.","В пятницу. Если повезёт, улечу пораньше.","금요일이요. 잘하면 더 이른 비행기 탈 수도 있고요."),
  D("A","Nice. Let's have dinner on Friday, then.","Отлично. Тогда давай в пятницу поужинаем.","좋네요. 그럼 금요일에 저녁 먹어요."),
  D("B","Sounds good. If I'm lucky, I might even make it by seven.","Давай. Если повезёт, даже к семи успею.","좋아요. 잘하면 일곱 시까지 갈 수도 있겠어요.",True),
 ],
 "notes": [
  N("will — уверенность, might — просто шанс. If I'm lucky, I'll get… звучит так, будто вы почти уверены; с might — скромнее и честнее.",
    "will은 확신, might는 가능성이에요. If I'm lucky, I'll get...이라고 하면 꽤 자신 있게 들리고, might를 쓰면 더 겸손하게 들려요."),
  N("Похожая короткая фраза: With any luck, we'll be there by noon — «Если повезёт, к полудню будем там».",
    "비슷한 표현으로 With any luck도 있어요. With any luck, we'll be there by noon처럼 말해요."),
  N("Для худшего сценария: If I'm unlucky / If I'm not lucky, I might… — «если не повезёт, могу…».",
    "안 좋은 경우를 말할 때는 If I'm unlucky나 If I'm not lucky를 써요."),
 ],
 "quiz": [
  BUILD("Если повезёт, может, дадут апгрейд.","잘하면 업그레이드 받을 수도 있겠어요.","If I'm lucky, I might get an upgrade.",["will","luck"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "If I'm lucky, I might get a window seat.","If I'll be lucky, I might get a window seat.",
       "В части с if будущее время не ставится: If I'm lucky.",
       "if 절에는 will을 쓰지 않아요. If I'm lucky라고 해요."),
 ],
}

L[83] = {
 "key": ["Let's see if", "Let me see if"],
 "meaning": N("«Давай проверим, …ли»: предлагаете выяснить что-то на деле, когда результат неизвестен. Здесь if значит «ли», а не «если», поэтому после него идёт обычный порядок слов, как в утверждении: Let's see if it works.",
              "결과를 모르는 일을 직접 확인해 보자고 제안할 때 써요. 여기서 if는 '만약'이 아니라 '~인지'라는 뜻이에요. 그래서 뒤에는 의문문이 아니라 평서문 어순이 와요. Let's see if it works처럼 말해요."),
 "work": [
  E("Let me see if the distributor can join the call at nine.","Сейчас узнаю, сможет ли дистрибьютор подключиться к звонку в девять.","대리점이 9시 통화에 들어올 수 있는지 한번 알아볼게요."),
  E("Let's see if the new detector solves the problem.","Посмотрим, решит ли новый детектор проблему.","새 디텍터로 문제가 해결되는지 한번 봐요."),
  E("Let me see if we have spare parts in stock.","Сейчас посмотрю, есть ли запчасти на складе.","재고에 예비 부품이 있는지 한번 볼게요."),
  E("Let's see if the hospital accepts our new price.","Посмотрим, примет ли больница нашу новую цену.","병원에서 새 가격을 받아들이는지 한번 봐요."),
 ],
 "life": [
  E("Let's see if the store is still open.","Посмотрим, открыт ли ещё магазин.","가게가 아직 열려 있는지 한번 봐요."),
  E("Let me see if my sister can babysit on Saturday.","Сейчас узнаю, сможет ли сестра посидеть с детьми в субботу.","토요일에 동생이 애들 봐줄 수 있는지 한번 알아볼게요."),
  E("Let's see if the kids want pizza tonight.","Давай спросим, хотят ли дети сегодня пиццу.","애들이 오늘 저녁에 피자 먹고 싶어 하는지 한번 물어봐요."),
  E("Let me see if there are any cheap flights to Osaka in March.","Сейчас посмотрю, есть ли дешёвые билеты в Осаку на март.","3월에 오사카 가는 싼 항공권 있는지 한번 볼게요."),
 ],
 "dialogue": [
  D("A","The printer isn't working again.","Принтер опять не работает.","프린터가 또 안 돼요."),
  D("B","Did you try turning it off and on?","Пробовал выключить и включить?","껐다가 다시 켜 봤어요?"),
  D("A","Not yet. Let's see if that helps.","Ещё нет. Посмотрим, поможет ли.","아직요. 그러면 되는지 한번 봐요."),
  D("B","Okay. If not, let's see if IT can come up.","Ладно. Если нет, узнаем, сможет ли подойти айтишник.","좋아요. 안 되면 IT팀이 올라올 수 있는지 한번 봐요.",True),
 ],
 "notes": [
  N("Let me see if… — когда проверяете сами: Let me see if he's in the office. Let's see if… — вместе или «посмотрим, как пойдёт».",
    "내가 직접 확인할 때는 Let me see if...라고 해요. Let's see if...는 같이 확인하자거나 '두고 보자'는 느낌이에요."),
  N("Частая ошибка: Let's see if is it open. После if — порядок как в утверждении: if it is open.",
    "Let's see if is it open처럼 의문문 어순으로 말하는 실수가 많아요. if 뒤에는 if it is open처럼 평서문 어순을 써요."),
  N("whether — то же, чуть официальнее: Let's see whether they agree. А We'll see — короткое «поживём — увидим».",
    "whether를 써도 같은 뜻인데 조금 더 격식 있어요. 짧게 We'll see라고 하면 '두고 보자'라는 뜻이에요."),
 ],
 "quiz": [
  BUILD("Посмотрим, остались ли места.","자리가 남았는지 한번 봐요.","Let's see if there are any seats left.",["is","some"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Let's see if the store is still open.","Let's see if is the store still open.",
       "После if (= «ли») — порядок слов как в утверждении.",
       "'~인지'라는 뜻의 if 뒤에는 평서문 어순을 써요."),
 ],
}

L[84] = {
 "key": ["might as well"],
 "meaning": N("«Раз уж так вышло, можно и…»: вариант не идеальный, но в сложившейся ситуации ничем не хуже других, так что почему бы и нет. После might as well — глагол в базовой форме. Тон немного смиренный: это не восторженное предложение, а «ну, так тому и быть».",
              "상황이 이미 이렇게 된 이상 다른 선택지보다 나을 것도 못할 것도 없으니 '그냥 ~하지 뭐' 하는 느낌이에요. might as well 뒤에는 동사원형이 와요. 적극적인 제안이라기보다 '어차피 손해 볼 것 없으니' 하는 체념 섞인 뉘앙스예요."),
 "work": [
  E("Since I'm in Lima anyway, I might as well visit the distributor.","Раз уж я в Лиме, заеду к дистрибьютору.","어차피 리마에 왔으니 대리점에도 들르지 뭐."),
  E("My flight's delayed. I might as well answer some emails.","Рейс задержали. Раз так, займусь пока почтой.","비행기가 지연됐네요. 그냥 메일 답장이나 해야겠어요."),
  E("They're late for the call. We might as well start without them.","Они опаздывают на звонок. Можно и начать без них.","그쪽이 통화에 늦네요. 그냥 우리끼리 먼저 시작하죠."),
  E("The engineer is already at the hospital, so he might as well check the other unit.","Инженер всё равно в больнице, пусть заодно проверит и второй аппарат.","엔지니어가 어차피 병원에 가 있으니까 다른 장비도 같이 봐 주면 되겠네요."),
 ],
 "life": [
  E("I'm already awake. I might as well go for a run.","Я всё равно проснулся. Пойду пробегусь.","이미 깼으니 그냥 뛰러 나가지 뭐."),
  E("It's on sale. You might as well buy two.","Скидка. Можешь и две взять.","세일하네. 그냥 두 개 사."),
  E("The traffic's terrible. We might as well take the subway.","Пробки жуткие. Можно и на метро поехать.","차가 너무 막히네. 그냥 지하철 타는 게 낫겠다."),
  E("It's already noon. We might as well have lunch here.","Уже полдень. Можно и пообедать здесь.","벌써 열두 시네요. 그냥 여기서 점심 먹고 가죠."),
 ],
 "dialogue": [
  D("A","Ugh, the last bus just left.","Ну вот, последний автобус ушёл.","아, 막차 방금 떠났어요."),
  D("B","Seriously? The next one is in an hour.","Серьёзно? Следующий через час.","진짜요? 다음 차는 한 시간 뒤인데."),
  D("A","Well, we might as well get something to eat while we wait.","Ну, тогда можно пока перекусить.","그럼 기다리는 동안 뭐라도 먹죠."),
  D("B","Nah, it's late. We might as well just take a taxi.","Не, уже поздно. Давай уж возьмём такси.","아니에요, 늦었어요. 그냥 택시 타죠.",True),
 ],
 "notes": [
  N("should — совет, «так правильно»; might as well — «хуже не будет, раз уж так». You should rest — забота; You might as well rest — «всё равно делать нечего».",
    "should는 그게 옳다는 조언이고, might as well은 '어차피 이렇게 된 거 그러는 게 낫겠다'는 뜻이에요. You might as well rest는 '어차피 할 것도 없으니 쉬어'라는 느낌이에요."),
  N("Можно ответить одной фразой: Might as well. — «Почему бы и нет». May as well — то же самое, но в американском реже.",
    "단독으로 Might as well.이라고 대답할 수도 있어요. may as well도 같은 뜻인데 미국에서는 덜 써요."),
  N("Ирония: I might as well be talking to a wall — «С тем же успехом можно говорить со стеной».",
    "비꼬는 말로도 써요. I might as well be talking to a wall은 '벽에 대고 말하는 거나 마찬가지네'라는 뜻이에요."),
 ],
 "quiz": [
  BUILD("Можно и пешком дойти.","그냥 걸어가지 뭐.","We might as well walk there.",["good","better"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "We might as well start.","We might as well to start.",
       "После might as well глагол идёт без to.",
       "might as well 뒤에는 to 없이 동사원형을 써요."),
 ],
}

L[85] = {
 "key": ["recommend"],
 "meaning": N("Recommend — «советовать, рекомендовать» блюдо, место, вещь или действие. После него: существительное (I recommend the steak), -ing (I recommend booking early) или that + подлежащее + глагол. Конструкция recommend you to do в американском звучит неестественно — частая ошибка.",
              "음식, 장소, 물건이나 행동을 '추천하다'라고 할 때 써요. recommend 뒤에는 명사, -ing, 또는 that절이 와요. 'recommend you to ~'라고 하기 쉬운데 자연스럽지 않으니 I recommend booking early처럼 말하세요."),
 "work": [
  E("For a small clinic, I'd recommend our mobile X-ray.","Для небольшой клиники я бы посоветовал наш мобильный рентген.","작은 의원이라면 저희 이동형 엑스레이를 추천드려요."),
  E("I'd recommend scheduling user training right after installation.","Я бы советовал запланировать обучение персонала сразу после установки.","설치가 끝나면 바로 사용자 교육 일정을 잡으시길 추천드려요."),
  E("Our distributor recommended a good customs broker in Tashkent.","Наш дистрибьютор посоветовал хорошего таможенного брокера в Ташкенте.","대리점에서 타슈켄트에 괜찮은 관세사를 추천해 줬어요."),
  E("I wouldn't recommend shipping by sea this time.","В этот раз я бы не советовал отправлять морем.","이번에는 해상 운송은 추천하지 않아요."),
 ],
 "life": [
  E("Can you recommend a good ramen place in Tokyo?","Посоветуешь хорошую раменную в Токио?","도쿄에 괜찮은 라멘집 추천해 줄 수 있어?"),
  E("My dentist recommended a softer toothbrush.","Стоматолог посоветовал щётку помягче.","치과 선생님이 더 부드러운 칫솔을 추천해 줬어요."),
  E("I'd recommend wearing comfortable shoes for the hike.","Советую надеть удобную обувь для похода.","등산 갈 때는 편한 신발 신는 걸 추천해요."),
  E("My trainer recommended stretching every morning.","Тренер посоветовал мне растягиваться каждое утро.","트레이너가 매일 아침 스트레칭을 하라고 추천해 줬어요."),
 ],
 "dialogue": [
  D("A","I'm going to Seoul next month. Any tips?","Еду в Сеул в следующем месяце. Есть советы?","다음 달에 서울 가요. 팁 있어요?"),
  D("B","Definitely. I recommend staying near Myeongdong.","Конечно. Советую остановиться рядом с Мёндоном.","그럼요. 명동 근처에 숙소 잡는 걸 추천해요."),
  D("A","Great. Can you recommend any good food?","Отлично. А что из еды посоветуешь?","좋네요. 맛있는 음식도 추천해 줄래요?"),
  D("B","You have to try Korean barbecue. I highly recommend it.","Обязательно попробуй корейское барбекю. Очень советую.","한국식 고기구이는 꼭 드셔 보세요. 강추해요.",True),
 ],
 "notes": [
  N("Ошибка: I recommend you to visit… Естественно: I recommend visiting… или I'd recommend that you visit…",
    "I recommend you to visit...는 어색해요. I recommend visiting... 또는 I'd recommend that you visit...라고 하세요."),
  N("I'd recommend… мягче и вежливее, чем I recommend… — удобно с клиентами и старшими.",
    "I'd recommend...는 I recommend...보다 부드럽고 공손해서 고객이나 윗사람에게 말할 때 좋아요."),
  N("Существительное: recommendation. Do you have any recommendations? / Thanks for the recommendation!",
    "명사형은 recommendation이에요. Do you have any recommendations?나 Thanks for the recommendation!처럼 써요."),
 ],
 "quiz": [
  BUILD("Советую бронировать заранее.","일찍 예약하는 걸 추천해요.","I recommend booking early.",["to","book"]),
  PICK("Что звучит естественно?","어느 쪽이 자연스러울까요?",
       "I recommend taking the express train.","I recommend you to take the express train.",
       "После recommend естественнее -ing или that-предложение, а не you to.",
       "recommend 뒤에는 -ing나 that절이 자연스러워요. you to는 어색해요."),
 ],
}

L[86] = {
 "key": ["I would", "I'd", "If I were you"],
 "meaning": N("«Я бы на твоём месте…»: мягко советуете, ставя себя на место собеседника. I would (I'd) + базовая форма глагола; часто подразумевается или звучит If I were you. Это тактичнее, чем прямое You should.",
              "상대 입장이 되어 '나라면 ~할 것 같아'라고 조언할 때 써요. I would(I'd) 뒤에 동사원형이 오고, 앞에 If I were you가 생략된 느낌이에요. You should보다 덜 강요하는 느낌이라 부드럽게 조언할 수 있어요."),
 "work": [
  E("I'd send the quote today, before they change their minds.","Я бы отправил КП сегодня, пока не передумали.","나라면 마음 바뀌기 전에 오늘 견적서를 보낼 것 같아요."),
  E("If I were you, I'd call the distributor before the tender.","На твоём месте я бы позвонил дистрибьютору до тендера.","저라면 입찰 전에 대리점에 전화해 보겠어요."),
  E("I wouldn't ship anything until we get the deposit.","Я бы ничего не отгружал, пока не получим предоплату.","저라면 선금 받기 전에는 아무것도 안 보낼 거예요."),
  E("I'd ask the hospital for a signed acceptance form first.","Я бы сначала попросил у больницы подписанный акт приёмки.","저라면 먼저 병원에 서명된 검수 확인서를 요청하겠어요."),
 ],
 "life": [
  E("If I were you, I'd see a doctor.","На твоём месте я бы сходил к врачу.","나라면 병원에 가 볼 것 같아."),
  E("I'd bring a jacket. It gets cold at night.","Я бы взял куртку. Ночью холодно.","나라면 재킷 챙길 것 같아요. 밤엔 추워지거든요."),
  E("I wouldn't drive downtown on a Friday night.","Я бы не поехал в центр на машине в пятницу вечером.","저라면 금요일 밤에 시내로 차 끌고 안 가요."),
  E("If I were you, I'd book the ryokan now.","На твоём месте я бы прямо сейчас забронировал рёкан.","나라면 지금 바로 료칸 예약하겠어."),
 ],
 "dialogue": [
  D("A","My client wants a bigger discount. What should I do?","Клиент хочет скидку побольше. Что делать?","고객이 할인을 더 해 달래요. 어떻게 하죠?"),
  D("B","I'd offer free training instead.","Я бы вместо этого предложил бесплатное обучение.","나라면 대신 무료 교육을 제안할 것 같아요."),
  D("A","That's smart. Would you put it in writing?","Умно. А ты бы закрепил это письменно?","좋은 생각이네요. 서면으로도 남기시겠어요?"),
  D("B","Yes, I would put everything in the contract.","Да, я бы всё прописал в контракте.","네, 나라면 다 계약서에 넣을 것 같아요.",True),
 ],
 "notes": [
  N("You should — прямой совет; I would — мягкий, «от себя». Со старшими и клиентами I'd… звучит вежливее.",
    "You should는 직접적인 조언이고, I would는 '내 경우라면'이라는 부드러운 조언이에요. 윗사람이나 고객에게는 I'd...가 더 공손하게 들려요."),
  N("If I were you — were для всех лиц. If I was you часто слышно в разговоре, но в учебниках и на экзаменах это ошибка.",
    "If I were you에서는 주어와 상관없이 were를 써요. 구어에서 If I was you도 들리지만 시험에서는 틀린 표현으로 봐요."),
  N("Отрицание I wouldn't… — мягкое «не советую»: I wouldn't eat there.",
    "I wouldn't...라고 하면 '나라면 안 할 것 같아'라는 부드러운 반대가 돼요. I wouldn't eat there처럼 말해요."),
 ],
 "quiz": [
  BUILD("На твоём месте я бы подождал.","나라면 기다릴 것 같아.","If I were you, I'd wait.",["was","will"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "If I were you, I'd take the job.","If I were you, I will take the job.",
       "«Я бы» — это would, а не will.",
       "'나라면 ~할 것 같아'는 will이 아니라 would를 써요."),
 ],
}

L[87] = {
 "key": ["Slow down", "going to"],
 "meaning": N("«Не спеши, а то…»: предупреждаете торопящегося человека о вероятных последствиях. be going to здесь — предсказание по тому, что видно прямо сейчас: «вот-вот поранишься». Звучит заботливо, но настойчиво.",
              "서두르는 사람에게 '천천히 해, 그러다 ~하겠어'라고 경고할 때 써요. be going to는 지금 눈앞의 상황을 근거로 곧 일어날 일을 예측하는 표현이에요. will보다 '이대로 가면 진짜 그렇게 된다'는 느낌이 강해요."),
 "work": [
  E("Slow down. You're going to burn out before the trade show.","Сбавь темп, а то выгоришь ещё до выставки.","좀 쉬엄쉬엄 해요. 그러다 전시회 전에 지쳐요."),
  E("Slow down. You're going to put the wrong price in the quote.","Не спеши, а то поставишь в КП не ту цену.","천천히 해요. 그러다 견적서에 가격 잘못 넣겠어요."),
  E("Slow down a little. The client is going to get lost.","Чуть помедленнее, клиент потеряет нить.","조금 천천히 하세요. 고객이 못 따라와요."),
  E("Slow down. You're going to scratch the detector.","Не торопись, а то поцарапаешь детектор.","천천히 해요. 그러다 디텍터 긁히겠어요."),
 ],
 "life": [
  E("Slow down. You're going to choke.","Не торопись, подавишься.","천천히 먹어. 그러다 목 막혀."),
  E("Slow down, kids! You're going to fall.","Дети, потише! Упадёте.","얘들아, 천천히! 그러다 넘어져."),
  E("Slow down! You're going to get a ticket.","Сбавь скорость, а то штраф выпишут.","속도 줄여. 그러다 딱지 떼여."),
  E("Slow down. You're going to spill your coffee.","Потише, кофе прольёшь.","천천히 해. 그러다 커피 쏟겠어."),
 ],
 "dialogue": [
  D("A","I have to finish these slides in ten minutes!","Мне надо доделать слайды за десять минут!","이 슬라이드 10분 안에 끝내야 돼요!"),
  D("B","Slow down. You're going to mix up the numbers.","Не спеши, перепутаешь цифры.","천천히 해요. 그러다 숫자 헷갈려요."),
  D("A","But the meeting starts at two!","Но встреча в два!","근데 회의가 두 시예요!"),
  D("B","Relax. Slow down, or you're going to send the wrong file.","Спокойно. Не спеши, а то отправишь не тот файл.","진정해요. 천천히 해요, 그러다 엉뚱한 파일 보내요.",True),
 ],
 "notes": [
  N("going to vs will: going to — когда признаки уже видны (человек бежит по мокрому полу). will — общий прогноз или решение в момент речи.",
    "be going to는 이미 징조가 보일 때 쓰고, will은 일반적인 예측이나 말하는 순간의 결정에 써요."),
  N("Slow down — не только про скорость: Could you slow down a little? — вежливая просьба говорить медленнее.",
    "slow down은 속도뿐 아니라 말할 때도 써요. 상대가 말이 빠르면 Could you slow down a little?이라고 부탁하세요."),
  N("Мягче: Take your time — «не спеши, время есть». Резче: Careful! / Watch out! — «Осторожно!»",
    "더 부드럽게는 Take your time(천천히 해도 돼요), 급할 때는 Careful!이나 Watch out!(조심해!)이라고 해요."),
 ],
 "quiz": [
  BUILD("Не спеши, а то поранишься.","천천히 해. 그러다 다쳐.","Slow down. You're going to hurt yourself.",["will","your"]),
  PICK("Человек бежит с полной кружкой. Что сказать?","누가 가득 찬 컵을 들고 뛰어가요. 뭐라고 할까요?",
       "Slow down. You're going to spill it.","Slow down. You spill it.",
       "Нужно предсказание по видимым признакам: be going to + глагол.",
       "눈앞의 상황으로 예측할 때는 be going to + 동사원형을 써요."),
 ],
}

L[88] = {
 "key": ["Can I just", "do I have to"],
 "meaning": N("Уточняете, можно ли сделать по-простому или обязательно по правилам. just — «просто, всего лишь», have to — обязанность. В обеих частях глагол в базовой форме. Незаменимо в поездках: аэропорт, отель, банк, визовый центр.",
              "간단한 방법으로 해도 되는지, 아니면 꼭 정해진 절차를 따라야 하는지 확인할 때 써요. just는 '그냥, 간단히', have to는 '꼭 ~해야 한다'는 의무를 나타내요. 공항, 호텔, 관공서처럼 규칙을 확인해야 할 때 정말 유용해요."),
 "work": [
  E("Can I just email the invoice? Or do I have to send the original?","Можно просто прислать счёт по почте? Или нужно отправить оригинал?","인보이스를 그냥 메일로 보내도 돼요? 아니면 원본을 보내야 해요?"),
  E("Can I just update the price? Or do I have to send a new quote?","Можно просто поправить цену? Или отправлять новое КП?","가격만 수정해도 돼요? 아니면 견적서를 새로 보내야 해요?"),
  E("Can I just carry the samples with me? Or do I have to declare them?","Можно просто провезти образцы с собой? Или их нужно декларировать?","샘플을 그냥 들고 가도 돼요? 아니면 신고해야 해요?"),
  E("Do I have to get the director's approval for this discount?","На эту скидку обязательно нужно одобрение директора?","이 할인은 꼭 임원 승인을 받아야 해요?"),
 ],
 "life": [
  E("Can I just walk in? Or do I have to make an appointment?","Можно просто прийти? Или нужно записаться?","그냥 가도 돼요? 아니면 꼭 예약해야 해요?"),
  E("Can I just pay by card? Or do I have to pay cash?","Можно просто картой? Или обязательно наличными?","그냥 카드로 내도 돼요? 아니면 꼭 현금으로 내야 해요?"),
  E("Can I just park here for five minutes?","Можно я просто постою здесь минут пять?","여기 그냥 5분만 주차해도 돼요?"),
  E("Do I have to take off my shoes in here?","Здесь обязательно снимать обувь?","여기서는 신발 벗어야 해요?"),
 ],
 "dialogue": [
  D("A","Good morning. How can I help you?","Доброе утро. Чем могу помочь?","안녕하세요. 무엇을 도와드릴까요?"),
  D("B","I'd like to change my seat. Can I just do it here?","Хочу поменять место. Можно просто здесь это сделать?","좌석을 바꾸고 싶은데요. 그냥 여기서 해도 돼요?"),
  D("A","Yes, but there's a small fee for exit rows.","Да, но за места у аварийного выхода небольшая доплата.","네, 비상구 좌석은 약간의 추가 요금이 있어요."),
  D("B","I see. Can I just take any aisle seat? Or do I have to pay for that too?","Понятно. А можно просто любое место у прохода? Или за это тоже платить?","그렇군요. 그냥 아무 통로 좌석이나 해도 돼요? 아니면 그것도 돈 내야 해요?",True),
 ],
 "notes": [
  N("О правилах в разговоре естественнее have to, а не must. Do I must…? — грамматическая ошибка.",
    "규칙을 물을 때 구어에서는 must보다 have to가 자연스러워요. Do I must...?는 문법적으로 틀린 말이에요."),
  N("Do I need to…? — то же, чуть мягче. «Не обязательно» — You don't have to. Не путайте с You mustn't — это «нельзя».",
    "Do I need to...?도 같은 뜻으로 조금 더 부드러워요. '안 해도 돼요'는 You don't have to이고, You mustn't는 '하면 안 돼요'라는 뜻이에요."),
  N("just смягчает любую просьбу: Can I just ask one quick question? — «Можно один вопросик?»",
    "just를 넣으면 요청이 부드러워져요. Can I just ask one quick question?처럼 말해 보세요."),
 ],
 "quiz": [
  BUILD("Можно просто оплатить картой?","그냥 카드로 내도 돼요?","Can I just pay by card?",["must","to"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Do I have to show my passport?","Do I must show my passport?",
       "С must вопрос не строится через do. В разговоре о правилах — Do I have to…?",
       "must는 do와 함께 의문문을 만들 수 없어요. 규칙을 물을 때는 Do I have to...?라고 해요."),
 ],
}

L[89] = {
 "key": ["All I need to do is", "All you need to do is", "All we need to do is", "All you have to do is"],
 "meaning": N("«Мне нужно всего лишь…»: подчёркиваете, что осталось одно простое действие. После is обычно идёт глагол в базовой форме без to (All I need to do is sign); с to тоже правильно. Поменяйте лицо — All you need to do is… — и получится простая инструкция для собеседника.",
              "해야 할 일이 딱 하나뿐이고 간단하다는 걸 강조할 때 써요. is 뒤에는 보통 to 없이 동사원형이 와요(to를 써도 틀리진 않아요). 주어를 바꿔 All you need to do is...라고 하면 '~하기만 하면 돼요'라고 안내하는 말이 돼요."),
 "work": [
  E("All I need to do is get the director's approval.","Осталось только получить одобрение директора.","이제 이사님 결재만 받으면 돼요."),
  E("All we need to do is confirm the delivery date.","Нам осталось только подтвердить дату поставки.","납기일만 확정하면 돼요."),
  E("All you need to do is send us the signed contract.","Вам нужно только прислать нам подписанный договор.","서명된 계약서만 보내 주시면 돼요."),
  E("All you have to do is position the patient and press this button.","Нужно лишь правильно уложить пациента и нажать эту кнопку.","환자 자세만 잡아 주고 이 버튼을 누르시면 돼요."),
 ],
 "life": [
  E("All I need to do is pack my suitcase.","Осталось только собрать чемодан.","이제 짐만 싸면 돼요."),
  E("All you need to do is add hot water.","Нужно всего лишь залить горячей водой.","뜨거운 물만 부으면 돼요."),
  E("All I need to do is pick up the kids, and then I'm free.","Осталось только забрать детей, и я свободен.","애들만 데리러 가면 그다음엔 자유예요."),
  E("All you have to do is scan this QR code.","Нужно всего лишь отсканировать этот QR-код.","이 QR 코드만 찍으면 돼요."),
 ],
 "dialogue": [
  D("A","Is the new software hard to install?","Новую программу сложно установить?","새 소프트웨어 설치하기 어려워요?"),
  D("B","Not at all. All you need to do is download it.","Вовсе нет. Нужно просто скачать.","전혀요. 다운로드만 하면 돼요."),
  D("A","And then I just restart the computer?","А потом просто перезагрузить компьютер?","그다음엔 컴퓨터만 재시작하면 돼요?"),
  D("B","Right. After that, all I need to do is set up your account.","Да. А потом мне останется только настроить твою учётную запись.","네. 그다음엔 제가 계정만 설정해 드리면 돼요.",True),
 ],
 "notes": [
  N("С to или без: All I need to do is (to) sign. В разговоре чаще без to — так короче и естественнее.",
    "All I need to do is (to) sign처럼 to는 넣어도 되고 빼도 돼요. 구어에서는 빼는 경우가 더 많아요."),
  N("С существительным — без do: All I need is a coffee. All I want is some sleep.",
    "명사가 올 때는 do 없이 All I need is a coffee, All I want is some sleep처럼 말해요."),
  N("Ошибка: All I need to do is signing. После is здесь не -ing, а базовая форма.",
    "All I need to do is signing은 틀려요. is 뒤에는 -ing가 아니라 동사원형을 써요."),
 ],
 "quiz": [
  BUILD("Мне нужно просто расписаться здесь.","여기 서명하기만 하면 돼요.","All I need to do is sign here.",["signing","are"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "All you need to do is press this button.","All you need to do is pressing this button.",
       "После All … need to do is — глагол в базовой форме.",
       "All ... need to do is 뒤에는 동사원형을 써요."),
 ],
}

L[90] = {
 "key": ["Do you want to", "should we"],
 "meaning": N("Предлагаете два варианта и даёте собеседнику выбрать: «Хочешь …? Или давай …?». Do you want to — о желании собеседника, should we — предложение сделать что-то вместе. В обеих частях глагол в базовой форме; в живой речи Do you want to часто звучит как wanna.",
              "상대에게 두 가지 선택지를 주고 고르게 할 때 써요. Do you want to는 상대가 원하는지를 묻고, should we는 '우리 ~할까?'라고 함께 하자는 제안이에요. 둘 다 뒤에 동사원형이 오고, 구어에서는 Do you want to가 wanna처럼 들리기도 해요."),
 "work": [
  E("Do you want to call the client? Or should we email him first?","Хочешь позвонить клиенту? Или сначала ему напишем?","고객한테 전화할래요? 아니면 먼저 이메일 보낼까요?"),
  E("Do you want to do the demo? Or should we ask the engineer?","Хочешь сам провести демонстрацию? Или попросим инженера?","데모 직접 할래요? 아니면 엔지니어한테 부탁할까요?"),
  E("Do you want to meet at the hotel? Or should we go straight to the hospital?","Хотите встретиться в отеле? Или поедем сразу в больницу?","호텔에서 만날까요? 아니면 바로 병원으로 갈까요?"),
  E("Do you want to join the call from Almaty? Or should we reschedule?","Подключишься к звонку из Алматы? Или перенесём?","알마티에서 통화 들어올래요? 아니면 일정을 바꿀까요?"),
 ],
 "life": [
  E("Do you want to eat out? Or should we just cook at home?","Хочешь поесть где-нибудь? Или приготовим дома?","외식할래요? 아니면 그냥 집에서 해 먹을까요?"),
  E("Do you want to go hiking? Or should we just stay in?","Хочешь в поход? Или просто посидим дома?","등산 갈래요? 아니면 그냥 집에 있을까요?"),
  E("Do you want to drive? Or should we take the train?","Хочешь поехать на машине? Или поедем на поезде?","차로 갈래요? 아니면 기차 탈까요?"),
  E("Do you want to come with us? Or should we pick you up later?","Поедешь с нами? Или заедем за тобой позже?","우리랑 같이 갈래? 아니면 나중에 데리러 갈까?"),
 ],
 "dialogue": [
  D("A","I'm starving. Do you want to grab lunch?","Умираю с голоду. Пообедаем?","배고파 죽겠어요. 점심 먹을래요?"),
  D("B","Sure. Should we try the new Thai place?","Давай. Может, попробуем новый тайский?","좋아요. 새로 생긴 태국 음식점 가 볼까요?"),
  D("A","It's always crowded at noon, though.","Там в обед всегда толпа.","근데 거긴 점심때 항상 붐벼요."),
  D("B","Then do you want to go now? Or should we order delivery?","Тогда хочешь пойти прямо сейчас? Или закажем доставку?","그럼 지금 갈래요? 아니면 배달시킬까요?",True),
 ],
 "notes": [
  N("Do you want me to…? — «Хочешь, я…?» (предложение помощи): Do you want me to drive? Не путайте с Do you want to drive? — «Хочешь сам повести?»",
    "Do you want me to...?는 '내가 ~해 줄까?'라는 뜻이에요. Do you want me to drive?(내가 운전할까?)와 Do you want to drive?(네가 운전할래?)를 구분하세요."),
  N("Should we…? — это предложение, а не «должны ли мы». Shall we…? — то же, но звучит более по-британски и формально.",
    "Should we...?는 '해야 하나요?'가 아니라 '~할까요?'라는 제안이에요. Shall we...?도 같은 뜻인데 더 영국식이고 격식 있게 들려요."),
  N("Можно в одном вопросе: Do you want to walk or take a taxi? Интонация: вверх на первом варианте, вниз на последнем.",
    "한 문장으로 Do you want to walk or take a taxi?라고 해도 돼요. 첫 번째 선택지는 올리고 마지막은 내려서 말해요."),
 ],
 "quiz": [
  BUILD("Хочешь пешком? Или поедем на машине?","걸어갈래요? 아니면 차 타고 갈까요?","Do you want to walk? Or should we drive?",["shall","me"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Should we order now?","Do we should order now?",
       "should сам образует вопрос, do не нужен: Should we…?",
       "should는 do 없이 그대로 앞으로 나와 의문문을 만들어요."),
 ],
}

L[91] = {
 "key": ["is fine", "are fine", "Any"],
 "meaning": N("«Любой … подойдёт»: вам действительно всё равно, какой вариант выберут. Any + существительное в единственном числе + is fine; во множественном — are fine. Звучит гибко и дружелюбно, но если о вас заботятся, лучше добавить хоть небольшое предпочтение — иначе может показаться равнодушием.",
              "어떤 것을 골라도 상관없다고 할 때 써요. Any 뒤에 단수 명사가 오면 is fine, 복수면 are fine을 써요. 상대가 신경 써서 물어볼 때 상관없다고만 하면 성의 없어 보일 수 있으니 가볍게 선호를 덧붙이면 좋아요."),
 "work": [
  E("Any time after 3 p.m. Seoul time is fine.","Любое время после трёх по Сеулу подойдёт.","서울 시간으로 오후 3시 이후면 아무 때나 괜찮아요."),
  E("Any format is fine, but PDF is best.","Любой формат подойдёт, но лучше PDF.","형식은 아무거나 괜찮은데 PDF가 제일 좋아요."),
  E("Any of these dates are fine for the installation.","Для установки подойдёт любая из этих дат.","설치는 이 날짜들 중에 아무 날이나 괜찮아요."),
  E("Any hotel near the hospital is fine.","Подойдёт любой отель рядом с больницей.","병원 근처면 아무 호텔이나 괜찮아요."),
 ],
 "life": [
  E("Any toppings are fine except olives.","Любые начинки подойдут, кроме оливок.","올리브만 빼고 토핑은 아무거나 괜찮아요."),
  E("Any movie is fine, as long as it's not scary.","Любой фильм пойдёт, лишь бы не страшный.","무섭지만 않으면 아무 영화나 괜찮아요."),
  E("Any day next week is fine for dinner.","Поужинать можно в любой день на следующей неделе.","저녁은 다음 주 아무 날이나 괜찮아요."),
  E("Any coffee is fine. Just no sugar.","Любой кофе подойдёт. Только без сахара.","커피는 아무거나 괜찮아요. 설탕만 빼 주세요."),
 ],
 "dialogue": [
  D("A","What time should I pick you up?","Во сколько за тобой заехать?","몇 시에 데리러 갈까요?"),
  D("B","Any time after nine is fine.","Любое время после девяти.","아홉 시 이후면 아무 때나 괜찮아요."),
  D("A","Great. And where do you want to eat?","Отлично. А где хочешь поесть?","좋아요. 그리고 어디서 먹고 싶어요?"),
  D("B","Any place is fine, but I'd love some Korean food.","Любое место, но я бы с удовольствием поел корейскую еду.","아무 데나 괜찮은데 한식이면 좋겠어요.",True),
 ],
 "notes": [
  N("Anything is fine — «что угодно», если категорию не называете. Whatever звучит небрежно и иногда грубо — лучше не отвечать так клиенту.",
    "범주를 말하지 않을 때는 Anything is fine이라고 해요. Whatever는 성의 없거나 무례하게 들릴 수 있어서 고객에게는 피하세요."),
  N("Any time is fine (любое время) и anytime — разные вещи. Thanks! — Anytime! значит «Обращайся!».",
    "Any time is fine(아무 때나 괜찮아요)과 별개로, 고맙다는 말에 Anytime!이라고 하면 '언제든지요!'라는 뜻이에요."),
  N("Добавьте условие, и ответ станет и гибким, и полезным: …as long as it's quiet / …, but not Monday.",
    "as long as...나 but not...을 붙이면 유연하면서도 구체적인 대답이 돼요."),
 ],
 "quiz": [
  BUILD("Подойдёт любой рейс после шести.","여섯 시 이후 비행기면 아무거나 괜찮아요.","Any flight after six is fine.",["are","every"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Any seat is fine.","Any seat are fine.",
       "seat — единственное число, значит is fine.",
       "seat가 단수이므로 is fine을 써요."),
 ],
}

L[92] = {
 "key": ["as I can", "as I could", "as possible", "as we can", "as you can"],
 "meaning": N("«Как можно …, изо всех сил»: показываете, что делаете максимум. as + прилагательное или наречие + as I can; о прошлом — as I could. as … as possible значит то же, но звучит чуть официальнее — частый вариант в деловых письмах.",
              "최대한 노력하고 있다는 걸 표현할 때 써요. as와 as 사이에 형용사나 부사를 넣고, 과거 일이면 as I could라고 해요. as ~ as possible도 같은 뜻인데 좀 더 격식 있어서 업무 이메일에서 자주 써요."),
 "work": [
  E("I'll send you the quote as soon as possible.","Пришлю КП как можно скорее.","견적서 최대한 빨리 보내 드릴게요."),
  E("We're shipping the parts as quickly as we can.","Отправляем запчасти так быстро, как только можем.","부품을 최대한 빨리 보내고 있어요."),
  E("I'll get you the registration documents as soon as I can.","Пришлю документы на регистрацию, как только смогу.","등록 서류는 최대한 빨리 보내 드릴게요."),
  E("I explained the warranty terms as clearly as I could.","Я объяснил условия гарантии так понятно, как только мог.","보증 조건을 최대한 알기 쉽게 설명했어요."),
 ],
 "life": [
  E("I visit my parents as often as I can.","Навещаю родителей как можно чаще.","부모님을 최대한 자주 찾아뵈려고 해요."),
  E("Try to drink as much water as you can.","Старайся пить как можно больше воды.","물을 최대한 많이 마셔요."),
  E("I packed as lightly as I could.","Я собрался как можно налегке.","짐을 최대한 가볍게 쌌어요."),
  E("I'm going to sleep as much as I can this weekend.","В эти выходные буду отсыпаться по полной.","이번 주말엔 최대한 많이 잘 거예요."),
 ],
 "dialogue": [
  D("A","Is the report ready yet? The boss is asking.","Отчёт готов? Шеф спрашивает.","보고서 다 됐어요? 부장님이 찾으세요."),
  D("B","Almost. I'm going as fast as I can.","Почти. Делаю как могу быстро.","거의요. 최대한 빨리 하고 있어요."),
  D("A","Okay. Just send it as soon as you can.","Ладно. Пришли, как только сможешь.","알겠어요. 되는 대로 빨리 보내 줘요."),
  D("B","Sure. I'll finish it as quickly as I can.","Конечно. Закончу как можно быстрее.","네. 최대한 빨리 끝낼게요.",True),
 ],
 "notes": [
  N("as soon as possible = ASAP. В письме клиенту ASAP может звучать резко; вежливее: at your earliest convenience.",
    "as soon as possible을 줄여 ASAP라고 하는데, 고객에게 쓰면 재촉하는 느낌이 들 수 있어요. 더 공손하게는 at your earliest convenience라고 해요."),
  N("О прошлом — could: I did it as well as I could. Ошибка: I ran as fast as I can.",
    "과거 일을 말할 때는 could를 써요. I ran as fast as I can은 틀리고 I ran as fast as I could가 맞아요."),
  N("С существительными: as much / as many + сущ. + as I can: I'll bring as many samples as I can.",
    "명사와 함께 쓸 때는 as much/many + 명사 + as I can 형태예요. I'll bring as many samples as I can처럼 말해요."),
 ],
 "quiz": [
  BUILD("Отвечу, как только смогу.","최대한 빨리 답장할게요.","I'll reply as soon as I can.",["could","possible"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "I ran as fast as I could.","I ran as fast as I can.",
       "Речь о прошлом, поэтому as I could.",
       "과거 일이므로 as I could를 써요."),
 ],
}

L[93] = {
 "key": ["no matter how"],
 "meaning": N("«Как бы ни…, сколько бы ни…»: что бы ни происходило, результат не меняется. no matter how + прилагательное или наречие + подлежащее + глагол: no matter how hard I try. Порядок слов обычный, как в утверждении, и but во второй части не нужен.",
              "아무리 ~해도 결과가 달라지지 않는다는 걸 말할 때 써요. no matter how 뒤에 형용사나 부사, 그리고 주어+동사가 평서문 어순으로 와요. no matter how hard I try처럼 쓰고, 뒤 문장에 but을 넣지 않아요."),
 "work": [
  E("No matter how good the price is, they want a bigger discount.","Какой бы хорошей ни была цена, им нужна скидка побольше.","가격이 아무리 좋아도 그쪽은 할인을 더 원해요."),
  E("No matter how busy I am, I answer distributors the same day.","Как бы я ни был занят, дистрибьюторам отвечаю в тот же день.","아무리 바빠도 대리점 연락에는 당일에 답해요."),
  E("No matter how small the order is, we take it seriously.","Каким бы маленьким ни был заказ, мы относимся к нему серьёзно.","주문이 아무리 작아도 저희는 신경 써서 처리해요."),
  E("No matter how early I start, the time difference with Mexico is tough.","Как рано я ни начинаю, разница во времени с Мексикой даётся тяжело.","아무리 일찍 시작해도 멕시코랑 시차 맞추는 건 힘들어요."),
 ],
 "life": [
  E("No matter how early I leave, I always hit traffic.","Как бы рано ни выехал, всегда попадаю в пробку.","아무리 일찍 나가도 항상 차가 막혀요."),
  E("No matter how tired you are, don't skip breakfast.","Как бы ты ни устал, не пропускай завтрак.","아무리 피곤해도 아침은 거르지 마요."),
  E("No matter how much I eat, I'm still hungry.","Сколько ни ем, всё равно голодный.","아무리 먹어도 계속 배고파요."),
  E("No matter how late it is, text me when you get home.","Как бы поздно ни было, напиши, когда доберёшься домой.","아무리 늦어도 집에 도착하면 문자해."),
 ],
 "dialogue": [
  D("A","You look exhausted.","Ты выглядишь вымотанным.","엄청 피곤해 보여요."),
  D("B","Jet lag. No matter how much I sleep, I'm still tired.","Джетлаг. Сколько ни сплю, всё равно уставший.","시차 때문에요. 아무리 자도 계속 피곤해요."),
  D("A","Try getting some sunlight in the morning. It really helps.","Попробуй утром побыть на солнце. Очень помогает.","아침에 햇볕을 좀 쬐어 봐요. 진짜 도움 돼요."),
  D("B","I'll try, but no matter how hard I try, my body thinks it's midnight.","Попробую, но как ни стараюсь, организм думает, что сейчас полночь.","해 볼게요. 근데 아무리 애써도 몸은 한밤중인 줄 알아요.",True),
 ],
 "notes": [
  N("Та же схема с другими словами: no matter what / where / who. No matter what happens, call me.",
    "같은 형태로 no matter what/where/who도 써요. No matter what happens, call me(무슨 일이 있어도 전화해)처럼 말해요."),
  N("However + прилагательное — книжный синоним: However hard I try… В разговоре чаще no matter how.",
    "However hard I try...도 같은 뜻이지만 더 문어적이에요. 말할 때는 no matter how가 더 자연스러워요."),
  N("Ошибки: No matter how hard do I try (вопросительный порядок) и No matter how hard I try, but… (лишнее but).",
    "No matter how hard do I try처럼 의문문 어순으로 쓰거나, 뒤에 but을 붙이는 실수를 조심하세요."),
 ],
 "quiz": [
  BUILD("Как бы я ни устал, я занимаюсь спортом.","아무리 피곤해도 운동은 해요.","No matter how tired I am, I exercise.",["do","but"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "No matter how hard I try, I can't do it.","No matter how hard do I try, I can't do it.",
       "После no matter how — порядок слов как в утверждении.",
       "no matter how 뒤에는 평서문 어순을 써요."),
 ],
}

L[94] = {
 "key": ["the better"],
 "meaning": N("«Чем …, тем лучше»: чем сильнее выражено качество, тем удобнее. the + сравнительная степень, the better — фраза закончена и без глагола: The sooner, the better. Полная схема с подлежащим и глаголом в обеих частях: The more you practice, the better you get.",
              "어떤 성질이 더할수록 더 좋다고 할 때 써요. 'the + 비교급, the better' 형태로 동사 없이도 완전한 말이 돼요. 길게 말하면 The more you practice, the better you get처럼 두 부분 모두에 주어와 동사를 넣을 수 있어요."),
 "work": [
  E("We need the signed contract. The sooner the better.","Нам нужен подписанный договор. Чем скорее, тем лучше.","서명된 계약서가 필요해요. 빠를수록 좋아요."),
  E("The smaller the detector, the better for mobile X-ray.","Чем компактнее детектор, тем лучше для мобильного рентгена.","이동형 엑스레이에는 디텍터가 작을수록 좋아요."),
  E("The more hospitals we visit, the better.","Чем больше больниц мы объедем, тем лучше.","병원을 많이 방문할수록 좋아요."),
  E("The earlier we submit the tender documents, the better.","Чем раньше подадим тендерные документы, тем лучше.","입찰 서류는 일찍 낼수록 좋아요."),
 ],
 "life": [
  E("For coffee, the stronger the better.","Кофе — чем крепче, тем лучше.","커피는 진할수록 좋아요."),
  E("The lighter the suitcase, the better.","Чем легче чемодан, тем лучше.","캐리어는 가벼울수록 좋아요."),
  E("The fresher the fish, the better the sushi.","Чем свежее рыба, тем вкуснее суши.","생선이 신선할수록 초밥이 맛있어요."),
  E("For a weekend trip, the closer the better.","Для поездки на выходные — чем ближе, тем лучше.","주말여행은 가까울수록 좋아요."),
 ],
 "dialogue": [
  D("A","When do you need the price list?","Когда нужен прайс-лист?","가격표 언제 필요하세요?"),
  D("B","The sooner the better, honestly. The client is waiting.","Честно — чем скорее, тем лучше. Клиент ждёт.","솔직히 빠를수록 좋아요. 고객이 기다리고 있거든요."),
  D("A","Got it. Should I include the detailed specs too?","Понял. Подробные характеристики тоже включить?","알겠어요. 상세 사양도 넣을까요?"),
  D("B","Yes, please. The more details, the better.","Да, пожалуйста. Чем подробнее, тем лучше.","네, 부탁해요. 자세할수록 좋아요.",True),
 ],
 "notes": [
  N("Не теряйте the в обеих частях: Sooner, better ✗ → The sooner, the better ✓.",
    "두 부분 모두에 the를 꼭 붙이세요. Sooner, better가 아니라 The sooner, the better예요."),
  N("Готовая фраза: The more, the merrier — «Чем больше, тем веселее», когда зовёте ещё людей.",
    "The more, the merrier는 '많을수록 즐겁다'는 뜻으로, 사람을 더 초대할 때 자주 써요."),
  N("Неправильные формы: good → better, bad → worse, much/many → more. The worse the weather, the longer the delays.",
    "불규칙 비교급에 주의하세요. good → better, bad → worse, much/many → more예요."),
 ],
 "quiz": [
  BUILD("Чем дешевле билет, тем лучше.","항공권은 쌀수록 좋아요.","The cheaper the flight, the better.",["more","best"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "The more you practice, the better you get.","More you practice, better you get.",
       "В этой конструкции the нужен в обеих частях.",
       "이 구문에서는 두 부분 모두에 the가 필요해요."),
 ],
}

L[95] = {
 "key": ["than I thought", "than I expected", "than we thought", "than you thought"],
 "meaning": N("«…, чем я думал»: реальность оказалась не такой, как вы ожидали. Сравнительная степень + than I thought (или than I expected). Подходит и для приятных сюрпризов, и для разочарований. Именно thought, в прошедшем: ожидание было до того, как вы узнали правду.",
              "실제가 예상과 다를 때 '생각보다 ~하네'라고 말하는 표현이에요. 비교급 뒤에 than I thought나 than I expected를 붙여요. 기대가 먼저 있었으니 think가 아니라 과거형 thought를 쓰는 점에 주의하세요."),
 "work": [
  E("The negotiation went better than I expected.","Переговоры прошли лучше, чем я ожидал.","협상이 생각보다 잘 됐어요."),
  E("Shipping costs are higher than we thought.","Доставка обходится дороже, чем мы думали.","운송비가 생각보다 비싸네요."),
  E("Customs clearance took longer than I thought.","Растаможка заняла больше времени, чем я думал.","통관이 생각보다 오래 걸렸어요."),
  E("The check-up center is busier than we thought.","В чекап-центре пациентов больше, чем мы думали.","검진센터가 생각보다 바빠요."),
 ],
 "life": [
  E("It's colder than I thought.","Холоднее, чем я думал.","생각보다 춥네요."),
  E("The kids got tired faster than I expected.","Дети устали быстрее, чем я ожидал.","애들이 생각보다 빨리 지쳤어요."),
  E("My new phone was cheaper than I thought.","Новый телефон обошёлся дешевле, чем я думал.","새 휴대폰이 생각보다 쌌어요."),
  E("Osaka was way more fun than I expected.","В Осаке оказалось гораздо веселее, чем я ожидал.","오사카가 생각보다 훨씬 재밌었어요."),
 ],
 "dialogue": [
  D("A","How was your first day in Mexico City?","Как прошёл первый день в Мехико?","멕시코시티에서 첫날 어땠어요?"),
  D("B","Great! The traffic was worse than I thought, though.","Отлично! Правда, пробки хуже, чем я думал.","좋았어요! 근데 차가 생각보다 더 막히더라고요."),
  D("A","Yeah, it's crazy. How about the food?","Да, там жуть. А еда как?","맞아요, 장난 아니죠. 음식은요?"),
  D("B","The food was way better than I expected.","Еда оказалась намного лучше, чем я ожидал.","음식은 생각보다 훨씬 맛있었어요.",True),
 ],
 "notes": [
  N("Усиление: much / a lot / way + сравнительная степень. way better than I thought — очень разговорно.",
    "비교급 앞에 much, a lot, way를 붙이면 '훨씬'이라는 뜻이 돼요. way는 아주 구어적인 표현이에요."),
  N("than I think — ошибка, если ожидание было раньше. Правильно: than I thought.",
    "예상이 이미 과거에 있었으므로 than I think가 아니라 than I thought라고 해야 해요."),
  N("Тот же смысл с другой стороны: That was easier than I thought = That wasn't as hard as I thought (урок 96).",
    "That was easier than I thought는 That wasn't as hard as I thought와 같은 뜻이에요. 다음 과에서 배워요."),
 ],
 "quiz": [
  BUILD("Встреча была короче, чем я думал.","회의가 생각보다 짧았어요.","The meeting was shorter than I thought.",["think","then"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "It's colder than I thought.","It's more cold than I thought.",
       "Короткие прилагательные получают -er: cold → colder.",
       "짧은 형용사는 -er을 붙여요. cold → colder예요."),
 ],
}

L[96] = {
 "key": ["as I thought", "as I expected", "as we thought", "as you thought"],
 "meaning": N("«Не так …, как я думал»: ожидание было сильнее, чем оказалось на деле. not as + прилагательное или наречие в обычной форме (не сравнительной!) + as I thought. Звучит мягче, чем фраза с -er than, поэтому удобно выражать облегчение или вежливо — лёгкое разочарование.",
              "예상했던 것만큼 ~하지 않다고 말할 때 써요. not as와 as 사이에는 비교급이 아니라 원래 형태의 형용사나 부사를 써요. 비교급 문장보다 부드럽게 들려서 안도감이나 가벼운 실망을 표현하기 좋아요."),
 "work": [
  E("The client wasn't as tough as I thought.","Клиент оказался не таким жёстким, как я думал.","고객이 생각보다 까다롭지 않았어요."),
  E("The installation didn't take as long as we thought.","Монтаж занял меньше времени, чем мы думали.","설치가 생각보다 오래 안 걸렸어요."),
  E("The new model isn't as heavy as I thought.","Новая модель не такая тяжёлая, как я думал.","새 모델이 생각보다 안 무겁네요."),
  E("The tender wasn't as competitive as we thought.","Конкуренция на тендере оказалась не такой жёсткой, как мы думали.","입찰 경쟁이 생각만큼 치열하지 않았어요."),
 ],
 "life": [
  E("The traffic wasn't as bad as I expected.","Пробки были не такие страшные, как я ожидал.","차가 생각보다 안 막혔어요."),
  E("The line wasn't as long as I thought.","Очередь была не такая длинная, как я думал.","줄이 생각보다 안 길었어요."),
  E("My new neighbor isn't as loud as I thought.","Новый сосед не такой шумный, как я думал.","새 이웃이 생각보다 안 시끄러워요."),
  E("Tokyo isn't as expensive as I thought.","Токио не такой дорогой, как я думал.","도쿄가 생각만큼 비싸진 않네요."),
 ],
 "dialogue": [
  D("A","How was the presentation?","Как прошла презентация?","발표 어땠어요?"),
  D("B","Honestly, it wasn't as scary as I thought.","Честно, не так страшно, как я думал.","솔직히 생각보다 안 떨렸어요."),
  D("A","See? I told you. Were the questions hard?","Вот видишь, я же говорил. Вопросы были сложные?","거봐요, 제가 그랬잖아요. 질문은 어려웠어요?"),
  D("B","Not really. They weren't as tricky as I expected.","Не особо. Не такие каверзные, как я ожидал.","별로요. 생각보다 까다롭지 않았어요.",True),
 ],
 "notes": [
  N("Ошибка: not as colder as. Между as … as — исходная форма: not as cold as.",
    "not as colder as처럼 비교급을 넣는 실수가 많아요. as와 as 사이에는 원래 형태인 cold를 써요."),
  N("not so … as — тоже правильно, но звучит книжно. В разговоре — not as.",
    "not so ... as도 맞지만 문어적이에요. 말할 때는 not as를 쓰세요."),
  N("Полезный ответ: Is it far? — Not as far as you'd think. — «Не так далеко, как кажется».",
    "Is it far?라는 질문에 Not as far as you'd think(생각만큼 멀지 않아요)라고 대답할 수 있어요."),
 ],
 "quiz": [
  BUILD("Перелёт был не таким долгим, как я думал.","비행이 생각보다 길지 않았어요.","The flight wasn't as long as I thought.",["longer","than"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "It's not as cold as I thought.","It's not as colder as I thought.",
       "Между as … as ставится исходная форма прилагательного.",
       "as와 as 사이에는 비교급이 아니라 원래 형태를 써요."),
 ],
}

L[97] = {
 "key": ["used to"],
 "meaning": N("«Привык к …»: что-то стало для вас обычным и уже не напрягает. be used to + существительное или -ing: I'm used to traveling. Процесс «привыкать» — get used to. Не путайте с used to + глагол — «раньше делал».",
              "어떤 일이 이제 익숙해서 불편하지 않다고 말할 때 써요. be used to 뒤에는 명사나 -ing가 와요(I'm used to traveling). 익숙해지는 과정은 get used to라고 하고, used to + 동사원형은 '예전에 ~했었다'라는 전혀 다른 뜻이니 헷갈리지 마세요."),
 "work": [
  E("I'm used to dealing with difficult clients.","Я привык иметь дело с трудными клиентами.","까다로운 고객 상대하는 데 익숙해요."),
  E("I'm used to taking calls at midnight because of Latin America.","Из-за Латинской Америки я привык созваниваться в полночь.","중남미 때문에 자정에 통화하는 건 익숙해요."),
  E("Our distributor isn't used to the new ordering system yet.","Наш дистрибьютор ещё не привык к новой системе заказов.","대리점이 아직 새 주문 시스템에 익숙하지 않아요."),
  E("The staff at the check-up center are getting used to the new equipment.","Персонал чекап-центра понемногу привыкает к новому оборудованию.","검진센터 직원들이 새 장비에 점점 익숙해지고 있어요."),
 ],
 "life": [
  E("I'm used to getting up early.","Я привык рано вставать.","일찍 일어나는 데 익숙해요."),
  E("My kids are used to me traveling a lot.","Дети привыкли, что я часто в разъездах.","애들은 제가 출장을 자주 가는 데 익숙해요."),
  E("I'm not used to wearing glasses yet.","Я ещё не привык носить очки.","아직 안경 쓰는 게 익숙하지 않아요."),
  E("My dog is used to riding in the car.","Моя собака привыкла ездить в машине.","우리 강아지는 차 타는 데 익숙해요."),
 ],
 "dialogue": [
  D("A","Don't you get tired of all the business trips?","Не устаёшь от всех этих командировок?","출장 다니는 거 안 힘들어요?"),
  D("B","Not really. I'm used to living out of a suitcase.","Не особо. Я привык жить на чемоданах.","별로요. 캐리어 들고 사는 데 익숙해요."),
  D("A","What about the jet lag? Are you used to that too?","А джетлаг? К нему тоже привык?","시차는요? 그것도 익숙해요?"),
  D("B","That's the hard part. I'm still not used to it.","Вот это сложно. До сих пор не привык.","그게 힘들어요. 아직도 익숙하지 않아요.",True),
 ],
 "notes": [
  N("Три похожие формы: used to do — «раньше делал», be used to doing — «привык», get used to doing — «привыкаю».",
    "used to do는 '예전에 ~했다', be used to doing은 '~에 익숙하다', get used to doing은 '~에 익숙해지다'예요."),
  N("Ошибка: I'm used to get up early. Здесь to — предлог, после него -ing: I'm used to getting up early.",
    "I'm used to get up early는 틀려요. 여기서 to는 전치사라서 뒤에 -ing가 와요."),
  N("Отличный ответ на How's the new job? — I'm getting used to it. — «Потихоньку привыкаю».",
    "How's the new job?이라는 질문에 I'm getting used to it(점점 익숙해지고 있어요)이라고 대답하면 좋아요."),
 ],
 "quiz": [
  BUILD("Я привык работать допоздна.","늦게까지 일하는 데 익숙해요.","I'm used to working late.",["work","use"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "I'm not used to driving on the left.","I'm not used to drive on the left.",
       "После be used to — существительное или -ing.",
       "be used to 뒤에는 명사나 -ing가 와요."),
 ],
}

L[98] = {
 "key": ["surprisingly"],
 "meaning": N("«На удивление, как ни странно»: что-то вышло вопреки ожиданиям. В начале предложения с запятой — комментарий ко всей ситуации (Surprisingly, it worked). Перед прилагательным — «на удивление»: surprisingly good. Подходит и для хорошего, и для плохого.",
              "예상과 달리 의외의 결과가 나왔을 때 써요. 문장 맨 앞에 Surprisingly, 를 쓰면 상황 전체에 대한 감상이 되고, 형용사 앞에 쓰면 '의외로 ~한'이라는 뜻이 돼요. 좋은 쪽, 나쁜 쪽 모두에 쓸 수 있어요."),
 "work": [
  E("Surprisingly, the client accepted our first offer.","Как ни странно, клиент принял наше первое предложение.","의외로 고객이 첫 제안을 받아들였어요."),
  E("The new detector sold surprisingly well in Peru.","Новый детектор на удивление хорошо продавался в Перу.","새 디텍터가 페루에서 의외로 잘 팔렸어요."),
  E("Surprisingly, customs in Tashkent took only two days.","Как ни странно, таможня в Ташкенте заняла всего два дня.","의외로 타슈켄트 통관이 이틀밖에 안 걸렸어요."),
  E("The video call with Mexico went surprisingly smoothly.","Видеозвонок с Мексикой прошёл на удивление гладко.","멕시코랑 화상 회의가 의외로 순조롭게 끝났어요."),
 ],
 "life": [
  E("Surprisingly, the train was on time.","Как ни странно, поезд пришёл вовремя.","의외로 기차가 제시간에 왔어요."),
  E("The kids were surprisingly quiet in the car.","Дети в машине вели себя на удивление тихо.","애들이 차에서 의외로 조용했어요."),
  E("My grandma is surprisingly good with smartphones.","Бабушка на удивление ловко управляется со смартфоном.","우리 할머니는 의외로 스마트폰을 잘 다루세요."),
  E("Surprisingly, I slept well on the flight.","Как ни странно, в самолёте я хорошо выспался.","의외로 비행기에서 잘 잤어요."),
 ],
 "dialogue": [
  D("A","How was the food in Tashkent?","Как тебе еда в Ташкенте?","타슈켄트 음식은 어땠어요?"),
  D("B","Surprisingly good! I loved the plov.","На удивление вкусно! Плов мне очень понравился.","의외로 맛있었어요! 플롭이 정말 좋았어요."),
  D("A","And the hotel? You were worried about it.","А отель? Ты же переживал.","호텔은요? 걱정했었잖아요."),
  D("B","It was surprisingly nice, actually.","Вообще-то, он был на удивление хороший.","사실 의외로 괜찮았어요.",True),
 ],
 "notes": [
  N("surprising — прилагательное (a surprising result), surprisingly — наречие (surprisingly good). Ошибка: surprising good.",
    "surprising은 형용사(a surprising result), surprisingly는 부사(surprisingly good)예요. surprising good이라고 하지 않도록 주의하세요."),
  N("Not surprisingly / Unsurprisingly — «как и следовало ожидать», для предсказуемых новостей.",
    "Not surprisingly나 Unsurprisingly는 '역시나, 예상대로'라는 뜻이에요."),
  N("Разговорные синонимы: Believe it or not, … / To my surprise, … — второй чуть официальнее.",
    "비슷한 표현으로 Believe it or not(믿기 힘들겠지만), To my surprise(놀랍게도)가 있어요. 뒤의 것이 조금 더 격식 있어요."),
 ],
 "quiz": [
  BUILD("Как ни странно, никто не опоздал.","의외로 아무도 안 늦었어요.","Surprisingly, nobody was late.",["surprising","were"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "The food was surprisingly good.","The food was surprising good.",
       "Перед прилагательным нужно наречие: surprisingly.",
       "형용사 앞에는 부사 surprisingly를 써요."),
 ],
}

L[99] = {
 "key": ["obviously"],
 "meaning": N("«Явно, очевидно, ясное дело»: то, что видно невооружённым глазом или и так всем понятно. Может стоять в начале (Obviously, …), в середине (He's obviously tired) или быть коротким ответом. Нюанс: Obviously! в ответ на вопрос может прозвучать как «ну это же очевидно» — слегка снисходительно.",
              "누가 봐도 분명한 사실이나 당연한 일을 말할 때 써요. 문장 앞이나 중간에 넣을 수 있고, 단독으로 대답할 수도 있어요. 다만 상대 질문에 Obviously!라고만 하면 '그걸 꼭 물어봐야 알아?'처럼 들릴 수 있으니 말투에 주의하세요."),
 "work": [
  E("The client was obviously interested in the new model.","Клиент явно заинтересовался новой моделью.","고객이 확실히 새 모델에 관심 있어 보였어요."),
  E("Obviously, we can't lower the price any further.","Понятно, что дальше снижать цену мы не можем.","당연히 가격을 더 내릴 수는 없어요."),
  E("The box was obviously damaged during shipping.","Коробку явно повредили при перевозке.","박스가 운송 중에 파손된 게 분명해요."),
  E("The hospital obviously needs more user training.","Больнице явно нужно больше обучения персонала.","그 병원은 확실히 사용자 교육이 더 필요해요."),
 ],
 "life": [
  E("The kids were obviously bored.","Детям явно было скучно.","애들이 확실히 지루해하더라고요."),
  E("You're obviously not feeling well. Go home.","Тебе явно нехорошо. Иди домой.","확실히 몸이 안 좋아 보여요. 집에 가세요."),
  E("The dog obviously wants to go for a walk.","Собака явно хочет гулять.","강아지가 확실히 산책 가고 싶어 하네요."),
  E("Obviously, I'll miss you while I'm away.","Конечно, я буду скучать, пока меня нет.","당연히 떨어져 있는 동안 보고 싶을 거야."),
 ],
 "dialogue": [
  D("A","Did you see Mark this morning? He looked terrible.","Видел Марка утром? Выглядел ужасно.","오늘 아침에 마크 봤어요? 상태가 안 좋아 보이던데."),
  D("B","Yeah, he obviously didn't sleep much.","Да, он явно мало спал.","네, 확실히 잠을 별로 못 잔 것 같아요."),
  D("A","He flew in from Bogotá last night.","Он вчера ночью прилетел из Боготы.","어젯밤에 보고타에서 왔대요."),
  D("B","Well, he obviously needs a day off.","Ну, ему явно нужен выходной.","그럼 확실히 하루 쉬어야겠네요.",True),
 ],
 "notes": [
  N("of course — согласие и разрешение («конечно!»), clearly — «явно» по признакам, чуть формальнее, obviously — «ясно же». На просьбу Can you help? отвечайте Of course!, а не Obviously!",
    "of course는 '물론이죠'라는 동의·허락, clearly는 좀 더 격식 있는 '분명히', obviously는 '당연히, 딱 봐도'예요. 부탁에는 Obviously!가 아니라 Of course!라고 대답하세요."),
  N("Obviously в начале фразы при собеседнике может звучать как «ты не видишь очевидного». Мягче: As you know, … / As you probably know, …",
    "상대에게 Obviously로 말을 시작하면 '이것도 몰라?'처럼 들릴 수 있어요. 부드럽게 하려면 As you know...라고 해요."),
  N("Прилагательное obvious: It's obvious. / That's an obvious mistake.",
    "형용사형은 obvious예요. It's obvious, That's an obvious mistake처럼 써요."),
 ],
 "quiz": [
  BUILD("Она явно нервничала перед встречей.","그 사람 회의 전에 확실히 긴장했었어요.","She was obviously nervous before the meeting.",["obvious","is"]),
  PICK("Друг просит: Can you help me move? Что ответить?","친구가 Can you help me move?라고 부탁해요. 뭐라고 대답할까요?",
       "Of course! What time?","Obviously! What time?",
       "На просьбу отвечают Of course. Obviously прозвучит как «это и так ясно» — слегка снисходительно.",
       "부탁에는 Of course라고 대답해요. Obviously는 '그걸 왜 물어봐'처럼 들릴 수 있어요."),
 ],
}

L[100] = {
 "key": ["thoroughly", "thorough"],
 "meaning": N("«Тщательно, досконально»: проверить, прочитать, вымыть или изучить, не пропустив ни одной мелочи. Наречие обычно стоит после глагола с дополнением: check the contract thoroughly. Произношение — [ˈθʌrəli], не путайте с through и though.",
              "하나도 빠뜨리지 않고 꼼꼼하게 확인하거나 살펴볼 때 써요. 보통 동사와 목적어 뒤에 와서 check the contract thoroughly처럼 말해요. 발음은 '써럴리'에 가깝고, through(쓰루)나 though(도우)와 헷갈리지 않도록 주의하세요."),
 "work": [
  E("Did you check the tender specs thoroughly?","Ты внимательно проверил требования тендера?","입찰 사양서 꼼꼼하게 확인했어요?"),
  E("The engineer inspected the X-ray system thoroughly.","Инженер тщательно осмотрел рентгеновскую систему.","엔지니어가 엑스레이 장비를 꼼꼼하게 점검했어요."),
  E("We tested every unit thoroughly.","Мы тщательно проверили каждый аппарат.","모든 장비를 꼼꼼하게 테스트했어요."),
  E("Let's go over the payment terms thoroughly.","Давай досконально пройдёмся по условиям оплаты.","결제 조건을 꼼꼼하게 같이 검토해요."),
 ],
 "life": [
  E("Cook the chicken thoroughly.","Курицу нужно как следует прожарить.","닭고기는 완전히 익혀요."),
  E("Rinse the vegetables thoroughly before cooking.","Перед готовкой тщательно промойте овощи.","요리하기 전에 채소를 꼼꼼하게 씻어요."),
  E("I thoroughly enjoyed the trip.","Поездка мне очень понравилась.","여행 정말 즐거웠어요."),
  E("I always check the reviews thoroughly before booking.","Перед бронированием я всегда тщательно читаю отзывы.","예약하기 전에 항상 후기를 꼼꼼하게 확인해요."),
 ],
 "dialogue": [
  D("A","The hospital sent back our proposal with questions.","Больница вернула наше предложение с вопросами.","병원에서 질문이랑 같이 제안서를 돌려보냈어요."),
  D("B","Really? I thought we checked it thoroughly.","Правда? Я думал, мы всё тщательно проверили.","정말요? 꼼꼼하게 확인한 줄 알았는데."),
  D("A","They want more details on the warranty.","Им нужно больше подробностей по гарантии.","보증 조건을 더 자세히 알고 싶대요."),
  D("B","Okay. This time, let's review every page thoroughly.","Ладно. На этот раз проверим каждую страницу досконально.","알겠어요. 이번엔 페이지마다 꼼꼼하게 검토해요.",True),
 ],
 "notes": [
  N("Прилагательное thorough: a thorough check. He's very thorough — «он очень дотошный», это комплимент.",
    "형용사는 thorough예요. a thorough check처럼 쓰고, He's very thorough라고 하면 '정말 꼼꼼한 사람이에요'라는 칭찬이 돼요."),
  N("thoroughly + enjoy / agree — «полностью, от души»: I thoroughly enjoyed it. Здесь смысл не «тщательно», а «очень».",
    "thoroughly enjoy, thoroughly agree처럼 쓰면 '꼼꼼하게'가 아니라 '완전히, 정말'이라는 뜻이에요."),
  N("Не ставьте наречие между глаголом и дополнением: read thoroughly the contract ✗ → read the contract thoroughly ✓. Похожие: carefully — «внимательно», in detail — «подробно».",
    "동사와 목적어 사이에 넣지 마세요. read the contract thoroughly가 맞아요. 비슷한 말로 carefully(주의 깊게), in detail(자세히)이 있어요."),
 ],
 "quiz": [
  BUILD("Пожалуйста, тщательно проверьте цифры.","숫자를 꼼꼼하게 확인해 주세요.","Please check the numbers thoroughly.",["thorough","careful"]),
  PICK("Что правильно?","어느 쪽이 맞을까요?",
       "Please read the contract thoroughly.","Please read thoroughly the contract.",
       "Наречие не ставится между глаголом и дополнением — только после дополнения.",
       "부사는 동사와 목적어 사이가 아니라 목적어 뒤에 와요."),
 ],
}
