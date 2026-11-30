# -*- coding: utf-8 -*-
from _helpers import E, D, N, BUILD, PICK
L = {}

L[1] = {
 "key": ["just"],
 "meaning": N("just + прошедшее время — «только что»: действие случилось буквально минуту назад. В американском разговорном это обычно Past Simple (I just got home), в британском чаще Present Perfect (I've just got home). just всегда стоит перед смысловым глаголом.",
   "just + 과거형은 '방금 ~했어요'라는 뜻으로, 바로 조금 전에 끝난 일을 말할 때 씁니다. 미국에서는 보통 과거형(I just got home)을, 영국에서는 현재완료(I've just got home)를 더 많이 씁니다. just는 항상 동사 바로 앞에 옵니다."),
 "work": [
  E("Our distributor in Almaty just confirmed the order.","Наш дистрибьютор в Алматы только что подтвердил заказ.","알마티 대리점이 방금 주문을 확정했어요."),
  E("I just sent you the updated quotation.","Я только что отправил вам обновлённое КП.","방금 수정한 견적서 보내드렸어요."),
  E("The detectors just cleared customs in Tashkent.","Детекторы только что прошли таможню в Ташкенте.","디텍터가 방금 타슈켄트 세관을 통과했어요."),
  E("I just landed in São Paulo.","Я только что приземлился в Сан-Паулу.","방금 상파울루에 도착했어요."),
 ],
 "life": [
  E("I just got home.","Я только что пришёл домой.","방금 집에 왔어요."),
  E("My wife just texted me from the store.","Жена только что написала мне из магазина.","아내가 방금 마트에서 문자 보냈어요."),
  E("I just finished my workout.","Я только что закончил тренировку.","방금 운동 끝났어요."),
  E("I just made a fresh pot of coffee.","Я только что сварил свежий кофе.","방금 커피 새로 내렸어요."),
 ],
 "dialogue": [
  D("A","Hey, where are you?","Ты где?","어디예요?"),
  D("B","I just got to the airport.","Я только что приехал в аэропорт.","방금 공항 도착했어요."),
  D("A","Great. Did you get my email? I just sent it.","Отлично. Получил моё письмо? Я только что отправил.","잘됐네요. 제 메일 받았어요? 방금 보냈는데."),
  D("B","Yes, I just read it. I'll reply from the lounge.","Да, только что прочитал. Отвечу из лаунджа.","네, 방금 읽었어요. 라운지에서 답장할게요.", True),
 ],
 "notes": [
  N("just и just now — не одно и то же. just now ставится в конец и требует Past Simple: I saw him just now. Сочетание I've seen him just now — ошибка.",
    "just와 just now는 다릅니다. just now는 문장 끝에 오고 과거형과만 씁니다. I saw him just now는 맞지만 I've seen him just now는 틀린 표현입니다."),
  N("Порядок слов: just — перед глаголом, а не после. I just sent it ✓ / I sent just it ✗. С have: I've just sent it.",
    "just는 동사 앞에 둡니다. I just sent it이 맞고 I sent just it은 틀립니다. 현재완료라면 I've just sent it처럼 have와 p.p. 사이에 넣습니다."),
  N("У just есть и другое значение — «просто, всего лишь»: I just want some coffee. Значение «только что» обычно понятно из прошедшего времени.",
    "just에는 '그냥, 단지'라는 뜻도 있습니다(I just want some coffee). 과거 시제와 함께 쓰이면 대부분 '방금'이라는 뜻으로 이해하면 됩니다."),
 ],
 "quiz": [
  BUILD("Я только что отправил вам письмо.","방금 메일 보내드렸어요.","I just sent you an email.",["now","have","sending"]),
  PICK("«Я только что вернулся из Алматы» — как сказать?","'방금 알마티에서 돌아왔어요'는?",
       "I just got back from Almaty.","I got just back from Almaty.",
       "just ставится перед глаголом: I just got back.",
       "just는 동사 앞에 와야 합니다: I just got back."),
 ],
}

L[2] = {
 "key": ["almost"],
 "meaning": N("almost — «почти» или «чуть не». С прошедшим временем означает, что событие едва не произошло, но всё-таки не случилось: I almost fell = я не упал. Ещё almost ставят перед all, every, no, числами и временем: almost everyone, almost midnight.",
   "almost는 '거의'라는 뜻이고, 과거형과 함께 쓰면 '~할 뻔했어요'가 됩니다. I almost fell은 실제로는 넘어지지 않았다는 뜻입니다. all, every, no, 숫자, 시간 앞에도 붙여서 almost everyone, almost midnight처럼 씁니다."),
 "work": [
  E("I almost missed my connecting flight in Istanbul.","Я чуть не опоздал на стыковочный рейс в Стамбуле.","이스탄불에서 환승 비행기 놓칠 뻔했어요."),
  E("We almost lost the tender in Lima.","Мы чуть не проиграли тендер в Лиме.","리마 입찰에서 떨어질 뻔했어요."),
  E("The installation is almost done.","Монтаж почти закончен.","설치가 거의 끝났어요."),
  E("Almost all our dealers came to the trade show.","На выставку приехали почти все наши дилеры.","전시회에 저희 딜러들이 거의 다 왔어요."),
 ],
 "life": [
  E("I almost forgot your birthday.","Я чуть не забыл про твой день рождения.","네 생일 깜빡할 뻔했어."),
  E("I almost burned the rice again.","Я опять чуть не сжёг рис.","또 밥 태울 뻔했어요."),
  E("It's almost midnight, and the kids are still awake.","Уже почти полночь, а дети всё не спят.","거의 자정인데 애들이 아직 안 자요."),
  E("I almost never go to the gym on Fridays.","По пятницам я почти никогда не хожу в спортзал.","금요일엔 헬스장에 거의 안 가요."),
 ],
 "dialogue": [
  D("A","You look out of breath.","Ты запыхался.","숨차 보이네요."),
  D("B","I almost missed the train. The traffic was terrible.","Чуть не опоздал на поезд. Пробки жуткие.","기차 놓칠 뻔했어요. 차가 엄청 막혔거든요."),
  D("A","Well, you made it. Are you ready for the presentation?","Ну, успел же. К презентации готов?","그래도 탔잖아요. 발표 준비됐어요?"),
  D("B","Almost. I just need five more minutes.","Почти. Мне нужно ещё минут пять.","거의요. 5분만 더 있으면 돼요.", True),
 ],
 "notes": [
  N("Частая ошибка: almost people. almost не ставится прямо перед существительным — нужно almost all people или просто most people.",
    "almost people은 흔한 실수입니다. almost는 명사 앞에 바로 오지 않으므로 almost all people 또는 most people이라고 해야 합니다."),
  N("nearly — почти синоним, чуть более британский. Но с отрицательными словами естественнее almost: almost never, almost nothing, almost nobody.",
    "nearly도 비슷한 뜻이지만 영국식 느낌이 조금 더 있습니다. never, nothing, nobody 같은 부정어 앞에서는 almost가 더 자연스럽습니다."),
  N("Как и русское «чуть не», I almost fell уже значит «не упал» — отрицание добавлять не нужно. I almost didn't... — это «чуть было не не...»: я едва успел / едва узнал.",
    "I almost fell 자체가 '넘어질 뻔했다(안 넘어졌다)'는 뜻이라 not을 붙이지 않습니다. I almost didn't ~는 '하마터면 못 ~할 뻔했다'는 뜻이 됩니다."),
 ],
 "quiz": [
  BUILD("Я чуть не оставил ноутбук в такси.","택시에 노트북 두고 내릴 뻔했어요.","I almost left my laptop in the taxi.",["not","miss","leave"]),
  PICK("«Почти все мои клиенты пользуются почтой»","'제 고객 거의 다 이메일을 써요'는?",
       "Almost all my clients use email.","Almost my clients use email.",
       "almost не ставится прямо перед существительным: нужно almost all.",
       "almost는 명사 앞에 바로 쓸 수 없어서 almost all이라고 해야 합니다."),
 ],
}

L[3] = {
 "key": ["yet"],
 "meaning": N("haven't + p.p. + yet — «ещё не (сделал)»: ожидаемое действие пока не случилось. Слово even усиливает: haven't even started — «даже не начинал», с оттенком удивления или досады. С прилагательными и временем — not even ... yet: It's not even nine yet.",
   "haven't + p.p. + yet은 '아직 ~ 안 했어요'라는 뜻으로, 일어나야 할 일이 아직 안 일어났을 때 씁니다. even을 넣으면 '아직 ~도 안 했어요'가 되어 놀람이나 답답함이 더해집니다. 시간이나 형용사와 함께 It's not even nine yet처럼도 씁니다."),
 "work": [
  E("The registration certificate hasn't come out yet.","Регистрационное удостоверение ещё не вышло.","등록증이 아직 안 나왔어요."),
  E("The hospital in Tashkent hasn't paid yet.","Больница в Ташкенте ещё не заплатила.","타슈켄트 병원이 아직 대금을 안 냈어요."),
  E("We haven't even received the tender documents yet.","Мы ещё даже тендерную документацию не получили.","아직 입찰 서류도 못 받았어요."),
  E("It's not even 7 a.m. in Mexico City yet.","В Мехико ещё даже семи утра нет.","멕시코시티는 아직 아침 7시도 안 됐어요."),
 ],
 "life": [
  E("I haven't eaten yet.","Я ещё не ел.","아직 밥 안 먹었어요."),
  E("The kids aren't even awake yet.","Дети ещё даже не проснулись.","애들이 아직 일어나지도 않았어요."),
  E("I haven't packed my suitcase yet.","Я ещё не собрал чемодан.","아직 짐 안 쌌어요."),
  E("My headache hasn't gone away yet.","Голова до сих пор не прошла.","두통이 아직 안 나았어요."),
 ],
 "dialogue": [
  D("A","How's the new proposal going?","Как продвигается новое предложение?","새 제안서는 어떻게 돼 가요?"),
  D("B","Honestly, I haven't even started yet.","Честно? Я ещё даже не начинал.","솔직히 아직 시작도 안 했어요."),
  D("A","Really? The deadline is Friday!","Серьёзно? Дедлайн в пятницу!","정말요? 마감이 금요일이잖아요!"),
  D("B","I know. The specs haven't come in yet.","Знаю. Спецификации ещё не пришли.","알아요. 사양서가 아직 안 왔어요.", True),
 ],
 "notes": [
  N("yet — в отрицаниях и вопросах, обычно в конце. В утверждении — already: I already ate / I haven't eaten yet. В вопросе yet = «уже»: Have you eaten yet?",
    "yet은 부정문과 의문문 끝에 옵니다. 긍정문에서는 already를 씁니다. 의문문의 yet은 '벌써, 이제'라는 뜻입니다(Have you eaten yet?)."),
  N("even ставится перед глаголом или прилагательным: haven't even started, not even ready. Это звучит эмоционально — «даже этого ещё нет».",
    "even은 동사나 형용사 앞에 둡니다(haven't even started, not even ready). '그것조차 아직'이라는 감정이 실립니다."),
  N("Если хочется подчеркнуть нетерпение, используйте still перед отрицанием: I still haven't heard back — «до сих пор ничего не ответили».",
    "답답함을 더 강조하고 싶으면 부정어 앞에 still을 씁니다. I still haven't heard back은 '아직도 답이 없어요'라는 뜻입니다."),
 ],
 "quiz": [
  BUILD("Я ещё даже не собрал чемодан.","아직 짐도 안 쌌어요.","I haven't even packed yet.",["already","ever"]),
  PICK("«Она ещё не позвонила»","'그녀가 아직 전화 안 했어요'는?",
       "She hasn't called yet.","She hasn't called already.",
       "В отрицании «ещё не» — yet, а не already.",
       "부정문에서 '아직'은 already가 아니라 yet입니다."),
 ],
}

L[4] = {
 "key": ["barely"],
 "meaning": N("barely — «еле-еле, едва»: что-то получилось, но с большим трудом, или почти не произошло. Форма предложения утвердительная, но смысл почти отрицательный: I barely slept = почти не спал. Отдельное not не нужно.",
   "barely는 '겨우, 간신히' 또는 '거의 ~ 못 했어요'라는 뜻입니다. 문장 모양은 긍정이지만 의미는 거의 부정에 가깝습니다. I barely slept는 '거의 못 잤어요'이므로 not을 따로 붙이지 않습니다."),
 "work": [
  E("I barely made it to the meeting in Bishkek.","Я еле успел на встречу в Бишкеке.","비슈케크 미팅에 겨우 도착했어요."),
  E("The truck barely fit through the hospital gate.","Грузовик еле проехал в ворота больницы.","트럭이 병원 정문을 겨우 통과했어요."),
  E("We barely met the tender deadline.","Мы еле уложились в срок подачи на тендер.","입찰 마감을 겨우 맞췄어요."),
  E("I can barely hear you. The connection is bad.","Я вас почти не слышу. Связь плохая.","잘 안 들려요. 연결이 안 좋네요."),
 ],
 "life": [
  E("The baby barely slept last night.","Малыш почти не спал этой ночью.","아기가 어젯밤에 거의 못 잤어요."),
  E("I can barely keep my eyes open.","У меня глаза слипаются.","눈이 감겨서 못 버티겠어요."),
  E("We barely caught the last train.","Мы еле успели на последний поезд.","막차를 겨우 탔어요."),
  E("My son barely touched his dinner.","Сын почти не притронулся к ужину.","아들이 저녁을 거의 안 먹었어요."),
 ],
 "dialogue": [
  D("A","How was the trip to Tashkent?","Как съездил в Ташкент?","타슈켄트 출장 어땠어요?"),
  D("B","Busy. I barely had time to eat.","Суматошно. Едва успевал поесть.","바빴어요. 밥 먹을 시간도 거의 없었어요."),
  D("A","You must be exhausted.","Ты, наверное, вымотан.","엄청 피곤하겠네요."),
  D("B","Yeah, I barely slept on the plane, too.","Да, ещё и в самолёте почти не спал.","네, 비행기에서도 거의 못 잤어요.", True),
 ],
 "notes": [
  N("barely уже несёт отрицательный смысл, поэтому I didn't barely sleep или I can't barely hear — ошибка. Правильно: I barely slept, I can barely hear.",
    "barely 자체에 부정의 의미가 있어서 I didn't barely sleep, I can't barely hear는 틀립니다. I barely slept, I can barely hear가 맞습니다."),
  N("hardly — близкий синоним «почти не». Но barely чаще подчёркивает «еле хватило»: She barely passed = всё-таки сдала, на грани.",
    "hardly도 '거의 ~ 않다'로 비슷하지만, barely는 '아슬아슬하게 해냈다'는 느낌이 더 강합니다. She barely passed는 결국 통과는 했다는 뜻입니다."),
  N("barely + число — «всего-то, едва»: barely twenty people. А конструкция I'd barely... when... значит «не успел я..., как...».",
    "barely + 숫자는 '겨우 ~밖에'라는 뜻입니다(barely twenty people). I'd barely ~ when ...은 '~하자마자 ...했다'는 의미입니다."),
 ],
 "quiz": [
  BUILD("Я еле держал глаза открытыми.","눈을 뜨고 있기도 힘들었어요.","I could barely keep my eyes open.",["not","didn't"]),
  PICK("«Я едва могу прочитать этот шрифт»","'이 글씨 거의 못 읽겠어요'는?",
       "I can barely read this font.","I can't barely read this font.",
       "barely уже отрицательное, второе отрицание не нужно.",
       "barely에 이미 부정의 뜻이 있어서 can't를 쓰지 않습니다."),
 ],
}

L[5] = {
 "key": ["by accident", "accidentally"],
 "meaning": N("by accident — «случайно, нечаянно, по ошибке»: вы сделали что-то не нарочно. Обычно стоит в конце фразы; синоним accidentally ставится перед глаголом. Ещё by accident значит «случайно, по стечению обстоятельств»: We met by accident.",
   "by accident는 '실수로, 모르고' 또는 '우연히'라는 뜻입니다. 보통 문장 끝에 오고, 같은 뜻의 accidentally는 동사 앞에 옵니다. We met by accident처럼 '우연히 만났다'는 뜻으로도 씁니다."),
 "work": [
  E("I deleted the distributor's email by accident.","Я случайно удалил письмо дистрибьютора.","실수로 대리점 메일을 지웠어요."),
  E("I accidentally sent the old price list to the dealer.","Я по ошибке отправил дилеру старый прайс-лист.","실수로 딜러한테 예전 가격표를 보냈어요."),
  E("Someone unplugged the X-ray system by accident.","Кто-то случайно выдернул рентген из розетки.","누가 실수로 엑스레이 장비 전원을 뽑았어요."),
  E("I accidentally joined the wrong video call.","Я по ошибке подключился не к тому видеозвонку.","실수로 다른 화상회의에 들어갔어요."),
 ],
 "life": [
  E("I locked myself out by accident.","Я случайно захлопнул дверь и остался снаружи.","실수로 문이 잠겨서 집에 못 들어갔어요."),
  E("My daughter accidentally broke my sunglasses.","Дочка нечаянно сломала мои солнечные очки.","딸이 실수로 제 선글라스를 부러뜨렸어요."),
  E("I put salt in my coffee by accident.","Я случайно насыпал в кофе соль.","실수로 커피에 소금을 넣었어요."),
  E("We found this café by accident.","На это кафе мы наткнулись случайно.","이 카페는 우연히 찾았어요."),
 ],
 "dialogue": [
  D("A","Why did I get your hotel booking?","Почему мне пришло твоё бронирование отеля?","왜 저한테 호텔 예약 메일이 왔죠?"),
  D("B","Oh no, I forwarded it to you by accident.","Ой, я переслал его тебе случайно.","아, 실수로 전달했네요."),
  D("A","No worries. Should I just delete it?","Ничего страшного. Мне его просто удалить?","괜찮아요. 그냥 지울까요?"),
  D("B","Yes, please. And I accidentally sent you my invoice, too.","Да, пожалуйста. И ещё я случайно отправил тебе свой счёт.","네, 부탁해요. 그리고 실수로 인보이스도 보냈어요.", True),
 ],
 "notes": [
  N("by accident и accidentally значат одно и то же, но стоят в разных местах: I deleted it by accident / I accidentally deleted it.",
    "by accident와 accidentally는 뜻이 같지만 위치가 다릅니다. by accident는 문장 끝, accidentally는 동사 앞에 옵니다."),
  N("Без артикля: by accident, а не by an accident. Вариант on accident встречается в американской речи, особенно у детей, но многие считают его ошибкой — надёжнее by accident.",
    "관사 없이 by accident라고 합니다. on accident는 미국에서 아이들이 많이 쓰지만 틀린 표현으로 보는 사람이 많으니 by accident가 안전합니다."),
  N("Противоположность — on purpose («нарочно»). Для счастливого совпадения подходит и by chance: I met her by chance in Rome.",
    "반대말은 on purpose(일부러)입니다. 좋은 우연을 말할 때는 by chance도 자주 씁니다."),
 ],
 "quiz": [
  BUILD("Я случайно удалил твоё сообщение.","실수로 네 메시지를 지웠어.","I deleted your message by accident.",["an","on","purpose"]),
  PICK("«Извини, я случайно взял твою ручку»","'미안해요, 실수로 펜을 가져갔어요'는?",
       "Sorry, I took your pen by accident.","Sorry, I took your pen by an accident.",
       "Устойчивое выражение by accident — без артикля.",
       "by accident는 관사 없이 쓰는 굳어진 표현입니다."),
 ],
}

L[6] = {
 "key": ["forgot to", "forget to"],
 "meaning": N("I forgot to + глагол — «я забыл (сделать)»: нужно было что-то сделать, но вылетело из головы, и это не сделано. После forgot идёт инфинитив с to. Если же сказать forgot + -ing, смысл меняется: это забыть о том, что уже сделал.",
   "I forgot to + 동사원형은 '~하는 걸 깜빡했어요'라는 뜻으로, 해야 할 일을 잊어서 안 했을 때 씁니다. forgot 뒤에 to부정사가 옵니다. forgot + -ing는 '이미 한 일을 잊었다'는 다른 뜻이 됩니다."),
 "work": [
  E("I forgot to send the invoice to the dealer in Lima.","Я забыл отправить счёт дилеру в Лиме.","리마 딜러한테 인보이스 보내는 걸 깜빡했어요."),
  E("I forgot to check the time difference with Brazil.","Я забыл учесть разницу во времени с Бразилией.","브라질이랑 시차 확인하는 걸 깜빡했어요."),
  E("Don't forget to bring the registration certificate.","Не забудьте взять регистрационное удостоверение.","등록증 챙기는 거 잊지 마세요."),
  E("I forgot to book an interpreter for the training.","Я забыл заказать переводчика на обучение.","교육 때 쓸 통역사 예약하는 걸 깜빡했어요."),
 ],
 "life": [
  E("I forgot to buy milk again.","Я опять забыл купить молоко.","또 우유 사는 걸 깜빡했어요."),
  E("I forgot to charge my phone last night.","Я вчера забыл поставить телефон на зарядку.","어젯밤에 휴대폰 충전하는 걸 깜빡했어요."),
  E("Oops, I forgot to set the alarm.","Ой, я забыл завести будильник.","아, 알람 맞추는 걸 깜빡했어요."),
  E("Did you forget to pick up the kids?","Ты что, забыл забрать детей?","애들 데리러 가는 거 깜빡했어?"),
 ],
 "dialogue": [
  D("A","Did you send the price list to the distributor?","Ты отправил прайс дистрибьютору?","대리점에 가격표 보냈어요?"),
  D("B","Oh no, I forgot to attach it!","Ой, я забыл его прикрепить!","아, 첨부하는 걸 깜빡했어요!"),
  D("A","It happens. Just send it again.","Бывает. Просто отправь ещё раз.","그럴 수 있죠. 다시 보내요."),
  D("B","I will. I also forgot to cc you, sorry.","Отправлю. И ещё я забыл поставить тебя в копию, извини.","그럴게요. 참조에 넣는 것도 깜빡했네요, 죄송해요.", True),
 ],
 "notes": [
  N("forgot to do — не сделал; forgot doing — забыл, что уже делал: I'll never forget meeting her. То же самое с remember: remember to call (не забудь) / remember calling (помню, как звонил).",
    "forgot to do는 '안 했다', forgot doing은 '한 사실을 잊었다'입니다. remember도 같습니다. remember to call은 '잊지 말고 전화해', remember calling은 '전화했던 기억이 난다'입니다."),
  N("Если вы оставили вещь в конкретном месте, лучше left: I left my phone at home. Просто I forgot my phone тоже можно, но без указания места.",
    "물건을 어디에 두고 왔다고 할 때는 left를 씁니다(I left my phone at home). 장소 없이 I forgot my phone이라고 하는 건 괜찮습니다."),
  N("Мягкий вариант — It slipped my mind («вылетело из головы»). Напоминание другому: Don't forget to...",
    "부드럽게 말하고 싶으면 It slipped my mind(깜빡했어요)라고 합니다. 남에게 상기시킬 때는 Don't forget to...를 씁니다."),
 ],
 "quiz": [
  BUILD("Я забыл зарядить телефон вчера вечером.","어젯밤에 휴대폰 충전하는 걸 깜빡했어요.","I forgot to charge my phone last night.",["charging","forget"]),
  PICK("«Я забыл запереть машину»","'차 잠그는 걸 깜빡했어요'는?",
       "I forgot to lock the car.","I forgot locking the car.",
       "Не сделал из-за забывчивости — forgot to + глагол. forgot locking значило бы «забыл, что запирал».",
       "안 한 일은 forgot to + 동사원형입니다. forgot locking은 '잠갔던 사실을 잊었다'는 뜻이 됩니다."),
 ],
}

L[7] = {
 "key": ["No wonder"],
 "meaning": N("No wonder + предложение — «неудивительно, что...», «то-то...»: вы узнали причину, и странная вещь вдруг стала понятной. Обычно сначала идёт причина или открытие, а потом No wonder с выводом. Можно сказать и коротко: Oh, no wonder!",
   "No wonder + 문장은 '어쩐지 ~하더라'라는 뜻으로, 이유를 알고 나서 이상했던 일이 이해될 때 씁니다. 이유를 먼저 듣고 No wonder로 반응하는 경우가 많습니다. 짧게 Oh, no wonder!라고만 해도 됩니다."),
 "work": [
  E("Our competitor cut prices. No wonder the dealer is pushing back.","Конкурент снизил цены. Неудивительно, что дилер упирается.","경쟁사가 가격을 내렸대요. 어쩐지 딜러가 버티더라고요."),
  E("No wonder the images look blurry. The detector isn't calibrated.","То-то снимки размытые — детектор не откалиброван.","어쩐지 영상이 흐리더라고요. 디텍터 보정이 안 돼 있었네요."),
  E("It's a holiday in Mexico? No wonder nobody's answering.","В Мексике сегодня праздник? Неудивительно, что никто не отвечает.","멕시코가 오늘 공휴일이에요? 어쩐지 아무도 안 받더라고요."),
  E("No wonder customs held it. The HS code was wrong.","Неудивительно, что таможня его задержала: код ТН ВЭД был неверный.","어쩐지 세관에서 잡더라고요. HS 코드가 틀렸었네요."),
 ],
 "life": [
  E("You ran ten kilometers? No wonder you're hungry.","Ты пробежал десять километров? Неудивительно, что ты голодный.","10킬로나 뛰었어? 어쩐지 배고프다 했어."),
  E("No wonder it's so cold. The window's open.","То-то так холодно — окно открыто.","어쩐지 춥더라. 창문이 열려 있네."),
  E("It's a holiday weekend. No wonder the mall is packed.","Праздничные выходные. Неудивительно, что в торговом центре толпа.","연휴구나. 어쩐지 쇼핑몰이 꽉 찼더라."),
  E("No wonder I can't sleep. I had three coffees today.","Неудивительно, что не могу уснуть: выпил сегодня три кофе.","어쩐지 잠이 안 오더라. 오늘 커피를 세 잔이나 마셨네."),
 ],
 "dialogue": [
  D("A","You look exhausted.","Ты выглядишь вымотанным.","엄청 피곤해 보여요."),
  D("B","I just flew in from São Paulo. It's a thirty-hour trip.","Я только что прилетел из Сан-Паулу. Это тридцать часов в пути.","상파울루에서 방금 왔어요. 30시간 걸려요."),
  D("A","Thirty hours? No wonder you look so tired.","Тридцать часов? Неудивительно, что ты такой уставший.","30시간이요? 어쩐지 피곤해 보이더라."),
  D("B","And no wonder I'm starving. I skipped the airplane food.","И неудивительно, что я голодный — я пропустил еду в самолёте.","어쩐지 배고프더라고요. 기내식을 안 먹었거든요.", True),
 ],
 "notes": [
  N("После No wonder идёт полное предложение с подлежащим и глаголом: No wonder you're tired. Отдельно, как реакция: No wonder! — «А, вот оно что!».",
    "No wonder 뒤에는 주어와 동사가 있는 완전한 문장이 옵니다. 단독으로 No wonder!라고 하면 '어쩐지!'라는 반응이 됩니다."),
  N("В письменной или более формальной речи — It's no wonder (that)... или Small wonder... В разговоре достаточно просто No wonder.",
    "글이나 격식 있는 말에서는 It's no wonder (that)...이나 Small wonder...를 씁니다. 대화에서는 No wonder만으로 충분합니다."),
  N("Не путайте с I wonder — «интересно, хотел бы знать». I wonder why он опоздал = вопрос; No wonder he was late = теперь понятно.",
    "I wonder와 헷갈리지 마세요. I wonder why...는 '왜 그런지 궁금하다', No wonder...는 '이제 이해가 된다'는 뜻입니다."),
 ],
 "quiz": [
  BUILD("То-то здесь так холодно.","어쩐지 여기 춥더라.","No wonder it's so cold in here.",["wonderful","why","that"]),
  PICK("«Неудивительно, что ты голодный. Ты пропустил обед»","'어쩐지 배고프더라. 점심 걸렀구나'는?",
       "No wonder you're hungry. You skipped lunch.","I wonder you're hungry. You skipped lunch.",
       "I wonder — «интересно», а «неудивительно» — это No wonder.",
       "I wonder는 '궁금하다'라는 뜻이고, '어쩐지'는 No wonder입니다."),
 ],
}

L[8] = {
 "key": ["good thing"],
 "meaning": N("It's a good thing + предложение — «хорошо, что...», «как хорошо, что...»: облегчение от того, что что-то сделали (или не сделали) и избежали проблемы. Чаще всего дальше идёт прошедшее время. В быстрой речи начало опускают: Good thing I checked!",
   "It's a good thing + 문장은 '~하길 잘했네요', '~해서 다행이에요'라는 뜻으로, 덕분에 문제를 피했을 때의 안도감을 표현합니다. 뒤에는 보통 과거형이 옵니다. 편하게 말할 때는 앞을 생략하고 Good thing I checked!라고도 합니다."),
 "work": [
  E("It's a good thing I double-checked the voltage.","Хорошо, что я перепроверил напряжение.","전압을 다시 확인하길 잘했어요."),
  E("Good thing we sent spare parts with the shipment.","Хорошо, что мы отправили запчасти вместе с грузом.","화물이랑 같이 부품을 보내길 잘했네요."),
  E("It's a good thing we didn't sign that contract.","Хорошо, что мы не подписали тот контракт.","그 계약서에 사인 안 하길 잘했어요."),
  E("Good thing I brought a backup laptop to the trade show.","Хорошо, что я взял на выставку запасной ноутбук.","전시회에 노트북 하나 더 챙겨 오길 잘했어요."),
 ],
 "life": [
  E("It's a good thing I brought an umbrella.","Хорошо, что я взял зонтик.","우산 챙겨 오길 잘했어요."),
  E("Good thing we booked the hotel in Tokyo early.","Хорошо, что мы заранее забронировали отель в Токио.","도쿄 호텔 일찍 예약하길 잘했네요."),
  E("It's a good thing the kids ate before we left.","Хорошо, что дети поели перед выходом.","나가기 전에 애들 밥 먹이길 잘했어요."),
  E("Good thing I checked the fridge. We're out of eggs.","Хорошо, что я заглянул в холодильник: яйца закончились.","냉장고 확인하길 잘했네. 계란이 다 떨어졌어."),
 ],
 "dialogue": [
  D("A","The highway is closed because of the snow.","Трассу закрыли из-за снега.","눈 때문에 고속도로가 통제됐대요."),
  D("B","Really? It's a good thing we took the train.","Правда? Хорошо, что мы поехали на поезде.","정말요? 기차 타길 잘했네요."),
  D("A","Yeah, but the train might be late, too.","Да, но поезд тоже может опоздать.","네, 근데 기차도 늦을 수 있어요."),
  D("B","Then it's a good thing I told the client we might be late.","Тогда хорошо, что я предупредил клиента, что мы можем опоздать.","그럼 고객한테 늦을 수도 있다고 말해 두길 잘했네요.", True),
 ],
 "notes": [
  N("Короткая разговорная форма — Good thing...: Good thing I checked. Более эмоционально — Thank God I...",
    "편하게는 Good thing...만 말합니다(Good thing I checked). 더 감정을 실으면 Thank God I...라고 합니다."),
  N("Не путайте с It's a good idea to... — это совет на будущее. It's a good thing... — облегчение по поводу того, что уже случилось.",
    "It's a good idea to...(~하는 게 좋겠어요)는 앞으로에 대한 조언이고, It's a good thing...은 이미 일어난 일에 대한 안도입니다."),
  N("Работает и с отрицанием: It's a good thing I didn't sign it. Противоположное чувство (сожаление) — I should have... (это будет в следующих уроках).",
    "부정문도 됩니다(It's a good thing I didn't sign it). 반대로 후회할 때는 I should have...를 씁니다."),
 ],
 "quiz": [
  BUILD("Хорошо, что мы выехали пораньше.","일찍 출발하길 잘했어요.","It's a good thing we left early.",["idea","leaving","to"]),
  PICK("«Хорошо, что я надел сапоги»","'부츠 신고 오길 잘했네요'는?",
       "It's a good thing I wore boots.","It's a good idea I wore boots.",
       "Облегчение о случившемся — It's a good thing. good idea — это совет.",
       "이미 한 일에 대한 안도는 It's a good thing입니다. good idea는 조언할 때 씁니다."),
 ],
}

L[9] = {
 "key": ["about time"],
 "meaning": N("It's about time — «давно пора», «наконец-то»: то, что происходит или должно произойти, по-хорошему должно было случиться раньше. После It's about time + подлежащее глагол стоит в прошедшем времени, хотя речь о настоящем: It's about time you went home. Без подлежащего — to + глагол: It's about time to go.",
   "It's about time은 '~할 때도 됐지', '진작 그랬어야지'라는 뜻으로, 이미 일어났어야 할 일에 씁니다. It's about time + 주어 뒤에는 지금 이야기라도 과거형 동사를 씁니다(It's about time you went home). 주어 없이 to + 동사원형도 가능합니다."),
 "work": [
  E("It's about time they paid that invoice.","Им давно пора оплатить этот счёт.","그 인보이스 결제할 때도 됐죠."),
  E("It's about time we updated our price list.","Нам давно пора обновить прайс-лист.","우리 가격표 업데이트할 때도 됐어요."),
  E("The certificate finally came through? It's about time!","Удостоверение наконец выдали? Давно пора!","등록증 드디어 나왔어요? 나올 때도 됐죠!"),
  E("It's about time we hired a service engineer in Brazil.","Нам давно пора нанять сервисного инженера в Бразилии.","브라질에 서비스 엔지니어 뽑을 때도 됐어요."),
 ],
 "life": [
  E("It's about time the kids went to bed.","Детям давно пора спать.","애들 잘 때도 됐어요."),
  E("It's about time I got a new phone.","Мне давно пора купить новый телефон.","저도 새 휴대폰 살 때도 됐어요."),
  E("It's about time we cleaned out the garage.","Нам давно пора разобрать гараж.","차고 정리할 때도 됐어요."),
  E("Spring's finally here. It's about time!","Наконец-то весна. Давно пора!","드디어 봄이네요. 올 때도 됐죠!"),
 ],
 "dialogue": [
  D("A","Guess what? Our distributor in Kazakhstan finally paid.","Угадай что? Наш дистрибьютор в Казахстане наконец заплатил.","있잖아요, 카자흐스탄 대리점이 드디어 돈을 보냈어요."),
  D("B","It's about time. The payment was three months late.","Давно пора. Оплата задержалась на три месяца.","그럴 때도 됐죠. 석 달이나 밀렸잖아요."),
  D("A","I know. Now we can ship the next order.","Знаю. Теперь можем отгружать следующий заказ.","그러니까요. 이제 다음 주문 출고할 수 있어요."),
  D("B","Great. And it's about time we took a day off, too.","Отлично. И нам тоже давно пора взять выходной.","잘됐네요. 우리도 이제 하루 쉴 때가 됐어요.", True),
 ],
 "notes": [
  N("После It's about time + подлежащее — прошедшее время: It's about time you went to bed, а не you go. Это похоже на русское «пора бы тебе лечь».",
    "It's about time + 주어 뒤에는 과거형이 옵니다. It's about time you went to bed가 맞고 you go는 어색합니다."),
  N("Фраза звучит с упрёком: «сколько можно ждать». С начальником или клиентом мягче сказать: It might be time to...",
    "이 표현에는 '진작 했어야지'라는 핀잔이 섞여 있습니다. 상사나 고객에게는 It might be time to...처럼 부드럽게 말하세요."),
  N("It's high time... — ещё сильнее («давным-давно пора»). А просто It's time to... — нейтрально, без упрёка: It's time to leave.",
    "It's high time...은 더 강한 표현입니다. It's time to...는 핀잔 없이 '~할 시간이에요'라는 중립적인 말입니다."),
 ],
 "quiz": [
  BUILD("Мне давно пора купить новую машину.","이제 차 바꿀 때도 됐어요.","It's about time I bought a new car.",["buy","to","for"]),
  PICK("«Тебе давно пора спать»","'이제 잘 때도 됐어요'는?",
       "It's about time you went to bed.","It's about time you go to bed.",
       "После It's about time + подлежащее нужен глагол в прошедшем времени.",
       "It's about time + 주어 뒤에는 과거형 동사를 씁니다."),
 ],
}

L[10] = {
 "key": ["a feeling", "bad feeling"],
 "meaning": N("I have a feeling + предложение — «мне кажется, у меня предчувствие, что...»: догадка по интуиции, без доказательств. I had a feeling — «я так и чувствовал», часто когда догадка оправдалась; тогда во второй части would вместо will. that после feeling обычно опускают.",
   "I have a feeling + 문장은 '왠지 ~일 것 같아요'라는 뜻으로, 근거 없이 직감으로 짐작할 때 씁니다. I had a feeling은 '왠지 ~일 것 같더라'로, 짐작이 맞았을 때 자주 쓰며 뒤에는 will 대신 would가 옵니다. feeling 뒤의 that은 보통 생략합니다."),
 "work": [
  E("I have a feeling the dealer will ask for a bigger discount.","Чувствую, дилер попросит скидку побольше.","왠지 딜러가 할인을 더 해 달라고 할 것 같아요."),
  E("I had a feeling the tender would get postponed.","Я так и чувствовал, что тендер перенесут.","왠지 입찰이 연기될 것 같더라고요."),
  E("I have a bad feeling about this shipment.","У меня плохое предчувствие насчёт этой отгрузки.","이번 선적은 왠지 느낌이 안 좋아요."),
  E("I have a feeling we'll win the deal in Peru.","Мне кажется, мы выиграем сделку в Перу.","왠지 페루 건은 따낼 것 같아요."),
 ],
 "life": [
  E("I have a feeling it's going to snow tonight.","Мне кажется, ночью пойдёт снег.","왠지 오늘 밤에 눈 올 것 같아요."),
  E("I had a feeling you'd say that.","Я так и знал, что ты это скажешь.","왠지 네가 그렇게 말할 것 같더라."),
  E("I have a feeling the kids are up to something.","Чую, дети что-то затевают.","왠지 애들이 뭔가 꾸미는 것 같아요."),
  E("I had a feeling the restaurant would be closed.","Я так и чувствовал, что ресторан будет закрыт.","왠지 그 식당 문 닫았을 것 같더라고요."),
 ],
 "dialogue": [
  D("A","The hospital still hasn't signed the order.","Больница так и не подписала заказ.","병원에서 아직도 주문서에 사인을 안 했어요."),
  D("B","I had a feeling they'd wait until the end of the month.","Я так и чувствовал, что они будут тянуть до конца месяца.","왠지 월말까지 기다릴 것 같더라고요."),
  D("A","Do you think we'll lose them?","Думаешь, мы их потеряем?","이러다 놓칠까요?"),
  D("B","No, I have a feeling they'll sign next week.","Нет, мне кажется, они подпишут на следующей неделе.","아니요, 왠지 다음 주에 사인할 것 같아요.", True),
 ],
 "notes": [
  N("Согласование времён: I had a feeling it would rain (не will). Просто I had a feeling! — «Я так и знал!»",
    "I had a feeling 뒤에는 시제를 맞춰 would를 씁니다(I had a feeling it would rain). I had a feeling!만 말하면 '그럴 줄 알았어!'라는 뜻입니다."),
  N("I feel like... — это «мне кажется (по моему мнению)» или «хочется»: I feel like pizza. I have a feeling... — именно предчувствие о том, чего вы пока не знаете.",
    "I feel like...는 '내 생각엔'이나 '~하고 싶다'(I feel like pizza)의 뜻이고, I have a feeling...은 아직 모르는 일에 대한 직감입니다."),
  N("I have a bad feeling about this — «у меня плохое предчувствие». В британской речи часто I've got a feeling...",
    "I have a bad feeling about this는 '느낌이 안 좋아요'라는 뜻입니다. 영국에서는 I've got a feeling...도 많이 씁니다."),
 ],
 "quiz": [
  BUILD("Чувствую, он опоздает.","왠지 그 사람 늦을 것 같아요.","I have a feeling he'll be late.",["feel","like","had"]),
  PICK("«Я так и чувствовал, что пойдёт снег»","'왠지 눈이 올 것 같더라고요'는?",
       "I had a feeling it would snow.","I had a feeling it will snow.",
       "После had a feeling — would, по правилу согласования времён.",
       "had a feeling 뒤에는 시제 일치로 would를 씁니다."),
 ],
}

L[11] = {
 "key": ["probably just"],
 "meaning": N("It's probably just... — «наверное, это просто...»: так успокаивают другого или себя, сводя проблему к чему-то мелкому и неопасному. Слово just здесь значит «всего лишь» и делает фразу мягче. Схема работает и с людьми: He's probably just busy.",
   "It's probably just...는 '아마 그냥 ~일 거예요'라는 뜻으로, 걱정하는 사람(또는 자신)을 안심시키며 별일 아니라고 말할 때 씁니다. 여기서 just는 '그냥, 별것 아닌'이라는 느낌을 줍니다. 사람에 대해서도 He's probably just busy처럼 씁니다."),
 "work": [
  E("It's probably just a loose cable.","Наверное, просто кабель отошёл.","아마 그냥 케이블이 헐거워진 걸 거예요."),
  E("He's probably just busy with the tender.","Он, наверное, просто занят тендером.","아마 그냥 입찰 때문에 바쁜 걸 거예요."),
  E("It was probably just a software glitch.","Наверное, это был просто сбой в программе.","아마 그냥 소프트웨어 오류였을 거예요."),
  E("They probably just forgot to reply.","Они, наверное, просто забыли ответить.","아마 그냥 답장하는 걸 깜빡했을 거예요."),
 ],
 "life": [
  E("It's probably just allergies.","Наверное, это просто аллергия.","아마 그냥 알레르기일 거예요."),
  E("The baby's probably just hungry.","Малыш, наверное, просто проголодался.","아기가 아마 그냥 배고픈 걸 거예요."),
  E("It's probably just the wind.","Наверное, это просто ветер.","아마 그냥 바람 소리일 거야."),
  E("Traffic's probably just bad because of the rain.","Наверное, просто пробки из-за дождя.","아마 그냥 비 때문에 길이 막히는 걸 거예요."),
 ],
 "dialogue": [
  D("A","My stomach has been hurting since lunch.","У меня с обеда болит живот.","점심 먹고 나서부터 배가 아파요."),
  D("B","It's probably just something you ate.","Наверное, просто съел что-то не то.","아마 그냥 뭘 잘못 먹어서 그럴 거예요."),
  D("A","Maybe. I also have a slight fever.","Может быть. Ещё и небольшая температура.","그럴 수도요. 열도 좀 있어요."),
  D("B","It's probably just a bug, but see a doctor if it gets worse.","Скорее всего, просто какая-то инфекция, но если станет хуже — сходи к врачу.","아마 그냥 가벼운 바이러스일 텐데, 심해지면 병원 가 보세요.", True),
 ],
 "notes": [
  N("Без just фраза звучит менее успокаивающе: It's probably a cold — просто предположение. С just — «ничего страшного, всего лишь простуда».",
    "just를 빼면(It's probably a cold) 단순한 추측이 됩니다. just가 들어가야 '별거 아니에요'라는 안심시키는 느낌이 납니다."),
  N("О прошлом — It was probably just...: It was probably just a mistake. О людях — He's probably just running late.",
    "지난 일은 It was probably just...로 말합니다. 사람에 대해서는 He's probably just running late처럼 씁니다."),
  N("Порядок слов: probably — после be, но перед смысловым глаголом: He's probably just busy / He probably just forgot.",
    "probably는 be동사 뒤, 일반동사 앞에 옵니다. He's probably just busy, He probably just forgot처럼 씁니다."),
 ],
 "quiz": [
  BUILD("Наверное, это просто плохая связь.","아마 그냥 연결 상태가 안 좋은 걸 거예요.","It's probably just a bad connection.",["maybe","only","be"]),
  PICK("«Он, наверное, просто забыл»","'아마 그냥 깜빡했을 거예요'는?",
       "He probably just forgot.","He's probably just forgot.",
       "С обычным глаголом в прошедшем времени is не нужен: He probably just forgot.",
       "일반동사 과거형 문장에는 is가 들어가지 않습니다: He probably just forgot."),
 ],
}

L[12] = {
 "key": ["must have", "must've"],
 "meaning": N("must have + p.p. — «наверное, (что-то) случилось», «видимо, ...»: уверенная догадка о прошлом по каким-то признакам. Глагол обязательно в третьей форме: must have gone, must have been. В речи сливается в must've.",
   "must have + p.p.는 '~했나 보네요', '분명 ~했을 거예요'라는 뜻으로, 어떤 단서를 보고 과거의 일을 강하게 추측할 때 씁니다. 동사는 반드시 과거분사(p.p.)를 씁니다(must have gone, must have been). 말할 때는 must've로 줄여 발음합니다."),
 "work": [
  E("The dealer must have seen our competitor's offer.","Дилер, видимо, видел предложение конкурента.","딜러가 경쟁사 제안서를 봤나 봐요."),
  E("The engineer must have installed the wrong software version.","Инженер, видимо, установил не ту версию ПО.","엔지니어가 소프트웨어 버전을 잘못 설치했나 봐요."),
  E("They must've paid. The money's in our account.","Видимо, они заплатили — деньги уже на счёте.","입금했나 봐요. 계좌에 돈이 들어왔어요."),
  E("My email must have gone to spam.","Моё письмо, наверное, попало в спам.","제 메일이 스팸함으로 갔나 봐요."),
 ],
 "life": [
  E("I must have left my keys in the car.","Наверное, я оставил ключи в машине.","차에 열쇠를 두고 왔나 봐요."),
  E("It must have rained last night.","Видимо, ночью шёл дождь.","어젯밤에 비가 왔나 봐요."),
  E("The kids must've eaten all the cookies.","Дети, видно, съели всё печенье.","애들이 과자를 다 먹었나 봐."),
  E("You must have been so tired after the flight.","Ты, наверное, так устал после перелёта.","비행기 타고 와서 엄청 피곤했겠다."),
 ],
 "dialogue": [
  D("A","The shipment arrived at the hospital two days early.","Поставка пришла в больницу на два дня раньше.","장비가 병원에 이틀 일찍 도착했어요."),
  D("B","Wow, customs must have cleared it fast.","Ого, таможня, видимо, быстро её оформила.","와, 통관이 빨리 됐나 보네요."),
  D("A","Yes, and the doctors are already using it.","Да, и врачи уже на нём работают.","네, 의사들이 벌써 쓰고 있어요."),
  D("B","They must have been really happy about that.","Они, наверное, были очень довольны.","엄청 좋아했나 보네요.", True),
 ],
 "notes": [
  N("После must have — только третья форма: must have gone ✓, must have went ✗. Это одна из самых частых ошибок.",
    "must have 뒤에는 꼭 p.p.를 씁니다. must have gone이 맞고 must have went는 틀립니다. 아주 흔한 실수예요."),
  N("Не путайте с обязанностью в прошлом: I had to go — «мне пришлось пойти». I must have gone — «я, наверное, ходил».",
    "과거의 의무와 헷갈리지 마세요. I had to go는 '가야 했다', I must have gone은 '갔었나 보다'입니다."),
  N("Отрицательная догадка — can't have / couldn't have + p.p.: He can't have finished already — «не может быть, чтобы он уже закончил».",
    "'~했을 리가 없다'는 can't have / couldn't have + p.p.로 말합니다. He can't have finished already는 '벌써 끝냈을 리가 없어요'입니다."),
 ],
 "quiz": [
  BUILD("Видимо, я оставил телефон в такси.","택시에 휴대폰을 두고 내렸나 봐요.","I must have left my phone in the taxi.",["had","leave","to"]),
  PICK("«Он, наверное, ушёл домой»","'그 사람 집에 갔나 봐요'는?",
       "He must have gone home.","He must have went home.",
       "После must have нужна третья форма: gone, а не went.",
       "must have 뒤에는 과거형 went가 아니라 p.p.인 gone을 씁니다."),
 ],
}

L[13] = {
 "key": ["I bet"],
 "meaning": N("I bet + предложение — «наверняка», «спорим, что...»: вы уверены в своей догадке. Никаких денег и пари здесь нет — это просто разговорное «я уверен». Часто так реагируют на рассказ собеседника: I bet you were nervous.",
   "I bet + 문장은 '분명 ~일 거예요', '~할걸요'라는 뜻으로, 자신 있게 짐작할 때 쓰는 구어체 표현입니다. 실제로 내기를 하는 게 아니라 '확실해요'라는 의미입니다. 상대 이야기에 I bet you were nervous처럼 공감하며 반응할 때 자주 씁니다."),
 "work": [
  E("I bet the dealer will ask for more time.","Спорим, дилер попросит отсрочку.","분명 딜러가 시간을 더 달라고 할 거예요."),
  E("I bet our competitor bid lower.","Наверняка конкурент дал цену ниже.","분명 경쟁사가 더 낮게 써냈을 거예요."),
  E("I bet the hospital will love the new detector.","Уверен, в больнице новый детектор понравится.","분명 병원에서 새 디텍터를 좋아할 거예요."),
  E("I bet customs will hold it again.","Спорим, таможня опять его задержит.","분명 세관에서 또 잡을 거예요."),
 ],
 "life": [
  E("I bet the kids are asleep already.","Дети наверняка уже спят.","애들 분명 벌써 자고 있을 거예요."),
  E("I bet it'll rain on our day off.","Спорим, в наш выходной пойдёт дождь.","분명 우리 쉬는 날에 비 올 거야."),
  E("I bet Tokyo is beautiful this time of year.","В Токио сейчас наверняка очень красиво.","지금 도쿄는 분명 예쁠 거예요."),
  E("I bet that new burger place is packed.","Спорим, в новой бургерной сейчас толпа.","새로 생긴 버거집 분명 사람 꽉 찼을 거야."),
 ],
 "dialogue": [
  D("A","I just got back from a week in Mexico City.","Я только что вернулся из Мехико, был там неделю.","멕시코시티에서 일주일 있다가 방금 돌아왔어요."),
  D("B","I bet the food was amazing.","Еда там наверняка была потрясающая.","음식 분명 끝내줬겠네요."),
  D("A","It was. But I had meetings every day.","Да. Но у меня каждый день были встречи.","맞아요. 근데 매일 미팅이 있었어요."),
  D("B","I bet you're tired, then. Get some rest.","Тогда ты наверняка устал. Отдохни.","그럼 분명 피곤하겠네요. 좀 쉬세요.", True),
 ],
 "notes": [
  N("I bet — разговорное «уверен». Мягче — I'd bet...; сильнее — I bet you anything... («голову даю на отсечение»). В деловом письме лучше I'm sure...",
    "I bet은 '확실해요'의 구어체입니다. I'd bet...은 조금 부드럽고, I bet you anything...은 훨씬 강합니다. 업무 메일에서는 I'm sure...가 적절합니다."),
  N("Yeah, I bet. с ироничной интонацией — «ну да, конечно» (я тебе не верю). Следите за тоном.",
    "Yeah, I bet.을 비꼬는 억양으로 말하면 '퍽이나 그러겠다'는 뜻이 됩니다. 억양에 주의하세요."),
  N("You bet! — другое выражение: «ещё бы!», «конечно!», а иногда «не за что» (в США).",
    "You bet!은 다른 표현으로 '물론이죠!', 미국에서는 '천만에요'라는 뜻으로도 씁니다."),
 ],
 "quiz": [
  BUILD("Ты наверняка рад, что сегодня пятница.","금요일이라 분명 좋겠네요.","I bet you're happy it's Friday.",["betting","sure","am"]),
  PICK("«Спорим, они уже уехали»","'분명 벌써 떠났을 거예요'는?",
       "I bet they already left.","I'm bet they already left.",
       "bet здесь — обычный глагол: I bet, без am.",
       "bet은 일반동사라서 am 없이 I bet이라고 합니다."),
 ],
}

L[14] = {
 "key": ["familiar"],
 "meaning": N("It looks familiar — «выглядит знакомо», «где-то я это уже видел»: вещь, место или человек кажутся знакомыми, но вспомнить точно не получается. С глаголами look (на вид), sound (на слух), seem (вообще). Отдельно: be familiar with — «хорошо знать, разбираться».",
   "It looks familiar는 '낯익은데요'라는 뜻으로, 사람이나 장소, 물건이 본 것 같은데 정확히 기억나지 않을 때 씁니다. 보이는 건 look, 들리는 건 sound, 전반적인 느낌은 seem과 함께 씁니다. be familiar with는 '~을 잘 알다'라는 다른 뜻입니다."),
 "work": [
  E("This error code looks familiar.","Этот код ошибки мне знаком.","이 에러 코드 낯익은데요."),
  E("You look familiar. Did we meet at the trade show in Moscow?","Ваше лицо мне знакомо. Мы не виделись на выставке в Москве?","낯이 익으시네요. 모스크바 전시회에서 뵀었나요?"),
  E("The name of that hospital sounds familiar.","Название этой больницы мне что-то знакомо.","그 병원 이름 들어 본 것 같아요."),
  E("Are you familiar with the tender rules in Chile?","Вы разбираетесь в тендерных правилах Чили?","칠레 입찰 규정 잘 아세요?"),
 ],
 "life": [
  E("This street looks familiar. Have we been here before?","Эта улица мне знакома. Мы тут уже были?","이 거리 낯익은데. 우리 여기 와 봤나?"),
  E("That song sounds familiar.","Эта песня какая-то знакомая.","그 노래 귀에 익은데요."),
  E("Your neighbor looks really familiar.","Лицо твоего соседа мне очень знакомо.","옆집 분 진짜 낯익어요."),
  E("Kyoto seemed strangely familiar to me.","Киото показался мне странно знакомым.","교토가 왠지 낯설지 않더라고요."),
 ],
 "dialogue": [
  D("A","Have you been to this restaurant before?","Ты был в этом ресторане раньше?","이 식당 와 본 적 있어요?"),
  D("B","I'm not sure, but it looks familiar.","Не уверен, но он кажется знакомым.","잘 모르겠는데 낯익네요."),
  D("A","Maybe you came here with the clients from Brazil.","Может, ты был здесь с клиентами из Бразилии.","브라질 고객들이랑 왔었나 봐요."),
  D("B","Right! And that waiter looks familiar, too.","Точно! И этот официант тоже кажется знакомым.","맞다! 저 웨이터도 낯익어요.", True),
 ],
 "notes": [
  N("Выбирайте глагол по органу чувств: look familiar — лицо, место, вещь; sound familiar — имя, песня, история; seem familiar — общее ощущение.",
    "감각에 따라 동사를 고릅니다. 얼굴, 장소, 물건은 look familiar, 이름, 노래, 이야기는 sound familiar, 전반적인 느낌은 seem familiar입니다."),
  N("familiar to и familiar with — разные: X is familiar to me — «X мне знаком»; I'm familiar with X — «я разбираюсь в X». I'm familiar to this — ошибка.",
    "familiar to와 familiar with는 다릅니다. X is familiar to me는 'X가 낯익다', I'm familiar with X는 'X를 잘 안다'입니다. I'm familiar to this는 틀린 표현입니다."),
  N("На выставке или конференции You look familiar. Have we met before? — вежливый способ начать разговор. Противоположное — unfamiliar.",
    "전시회나 학회에서 You look familiar. Have we met before?는 대화를 시작하기 좋은 정중한 말입니다. 반대말은 unfamiliar입니다."),
 ],
 "quiz": [
  BUILD("Это имя кажется мне знакомым.","그 이름 들어 본 것 같아요.","That name sounds familiar to me.",["with","family","listens"]),
  PICK("«Я хорошо знаю эту программу»","'이 소프트웨어 잘 알아요'는?",
       "I'm familiar with this software.","I'm familiar to this software.",
       "«Разбираться в чём-то» — be familiar with.",
       "'~을 잘 안다'는 be familiar with입니다."),
 ],
}

L[15] = {
 "key": ["I think I've", "I think we've"],
 "meaning": N("I think I've + p.p. — «кажется, я уже (делал/видел/бывал)»: осторожно говорим о своём опыте, когда не уверены на сто процентов. Время Present Perfect, поэтому точный момент в прошлом не называем. Так же говорят о только что случившемся: I think I've lost my wallet.",
   "I think I've + p.p.는 '~해 본 것 같아요'라는 뜻으로, 경험이 확실하지 않을 때 조심스럽게 말하는 표현입니다. 현재완료이므로 구체적인 과거 시점은 함께 쓰지 않습니다. I think I've lost my wallet처럼 방금 생긴 일에도 씁니다."),
 "work": [
  E("I think I've met their CEO before.","Кажется, я уже встречался с их гендиректором.","그 회사 대표님 전에 뵌 것 같아요."),
  E("I think we've worked with this dealer before.","Кажется, мы уже работали с этим дилером.","이 딜러랑 전에 일해 본 것 같아요."),
  E("I think I've seen this detector problem before.","Кажется, я уже сталкивался с такой проблемой детектора.","디텍터에서 이런 문제 전에 본 것 같아요."),
  E("I think we've already sent them the specs.","Кажется, мы уже отправили им спецификации.","그쪽에 사양서 이미 보낸 것 같아요."),
 ],
 "life": [
  E("I think I've lost my car keys.","Кажется, я потерял ключи от машины.","차 키를 잃어버린 것 같아요."),
  E("I think I've seen this movie.","Кажется, я уже смотрел этот фильм.","이 영화 본 것 같아요."),
  E("I think I've been to this ramen shop in Osaka.","Кажется, я уже был в этой раменной в Осаке.","오사카에서 이 라멘집 가 본 것 같아요."),
  E("I think we've had this conversation before.","По-моему, мы это уже обсуждали.","우리 이 얘기 전에 한 것 같은데."),
 ],
 "dialogue": [
  D("A","Do you know Dr. Petrova from the city clinic?","Ты знаешь доктора Петрову из городской клиники?","시립 병원 페트로바 선생님 알아요?"),
  D("B","I think I've heard of her, but we've never met.","Кажется, я о ней слышал, но мы не встречались.","들어 본 것 같은데 만난 적은 없어요."),
  D("A","She's coming to our seminar next week.","Она придёт на наш семинар на следующей неделе.","다음 주 우리 세미나에 오세요."),
  D("B","Oh, wait. I think I've seen her name on the guest list.","А, подожди. Кажется, я видел её имя в списке гостей.","아, 잠깐만요. 참석자 명단에서 이름 본 것 같아요.", True),
 ],
 "notes": [
  N("С Present Perfect не называют точное время: I think I saw him yesterday ✓ / I think I've seen him yesterday ✗.",
    "현재완료에는 구체적인 과거 시점을 쓰지 않습니다. I think I saw him yesterday가 맞고 I think I've seen him yesterday는 틀립니다."),
  N("Отрицание строится через don't think: I don't think I've ever tried it — так звучит естественно. I think I haven't ever... — неуклюже.",
    "부정은 don't think로 만듭니다. I don't think I've ever tried it이 자연스럽고 I think I haven't ever...는 어색합니다."),
  N("heard of — «слышал о существовании», heard — «слышал сам (звук, песню)»: I think I've heard of that company / I think I've heard this song.",
    "heard of는 '~에 대해 들어 봤다(존재를 안다)', heard는 '직접 들었다'입니다."),
 ],
 "quiz": [
  BUILD("Кажется, я уже слышал эту песню.","이 노래 들어 본 것 같아요.","I think I've heard this song before.",["hear","did","yesterday"]),
  PICK("«По-моему, я никогда это не пробовал»","'그거 먹어 본 적 없는 것 같아요'는?",
       "I don't think I've ever tried it.","I think I haven't ever tried it.",
       "В английском отрицание обычно переносят в think: I don't think...",
       "영어에서는 보통 think 쪽을 부정해서 I don't think...라고 합니다."),
 ],
}

L[16] = {
 "key": ["in a while", "in ages", "in years"],
 "meaning": N("I haven't + p.p. + in a while — «давно не (делал)»: с прошлого раза прошло много времени, часто с ноткой «соскучился». Время — Present Perfect с отрицанием. Сильнее и разговорнее: in ages, in years.",
   "I haven't + p.p. + in a while은 '~한 지 오래됐어요', '~하는 거 오랜만이에요'라는 뜻입니다. 마지막으로 한 뒤 시간이 꽤 지났을 때 쓰며, 그리운 느낌이 담기기도 합니다. 현재완료 부정형을 쓰고, 더 강하게는 in ages, in years라고 합니다."),
 "work": [
  E("I haven't been to Lima in a while.","Я давно не был в Лиме.","리마에 간 지 오래됐네요."),
  E("We haven't heard from the dealer in Chile in a while.","От дилера в Чили давно ничего не слышно.","칠레 딜러한테서 연락 온 지 오래됐어요."),
  E("I haven't done a product demo in ages.","Я сто лет не проводил демонстрацию продукта.","제품 시연해 본 지 진짜 오래됐어요."),
  E("We haven't had a team dinner in a while.","У нас давно не было ужина всей командой.","팀 회식한 지 오래됐네요."),
 ],
 "life": [
  E("I haven't been to the gym in a while.","Я давно не ходил в спортзал.","헬스장 간 지 오래됐어요."),
  E("I haven't cooked dinner in ages.","Я сто лет не готовил ужин.","저녁 해 먹은 지 진짜 오래됐어요."),
  E("We haven't been to Japan in years.","Мы уже несколько лет не были в Японии.","일본 가 본 지 몇 년 됐어요."),
  E("I haven't talked to my college friends in a while.","Я давно не общался с друзьями по универу.","대학 친구들이랑 연락한 지 오래됐어요."),
 ],
 "dialogue": [
  D("A","Hey, Jun! I haven't seen you in a while.","Привет, Джун! Давно тебя не видел.","준! 진짜 오랜만이에요."),
  D("B","I know! I've been traveling for work a lot.","Да уж! Я много езжу по командировкам.","그러게요! 출장을 많이 다녔어요."),
  D("A","Let's grab a drink. We haven't done that in ages.","Давай выпьем. Мы сто лет этого не делали.","한잔해요. 같이 마신 지 진짜 오래됐잖아요."),
  D("B","Sounds great. I haven't been out with friends in a while.","Отлично. Я давно никуда не выбирался с друзьями.","좋아요. 친구들이랑 노는 거 오랜만이에요.", True),
 ],
 "notes": [
  N("in a while в отрицании — «давно»; в утверждении — «скоро, через некоторое время»: See you in a while. Не перепутайте.",
    "부정문의 in a while은 '오랫동안', 긍정문에서는 '잠시 후에'라는 뜻입니다(See you in a while). 헷갈리지 마세요."),
  N("Тот же смысл: It's been a while since I + прошедшее время: It's been a while since I drove. Очень разговорно — in forever: I haven't seen him in forever.",
    "같은 뜻으로 It's been a while since I + 과거형도 씁니다. 아주 편하게는 in forever라고도 합니다."),
  N("Long time no see — устойчивое приветствие, но I haven't seen you in a while звучит полнее и естественнее. since long time — ошибка.",
    "Long time no see는 굳어진 인사말이지만 I haven't seen you in a while이 더 자연스럽습니다. since long time은 틀린 표현입니다."),
 ],
 "quiz": [
  BUILD("Я давно не ел пиццу.","피자 먹는 거 오랜만이에요.","I haven't had pizza in a while.",["since","didn't","long"]),
  PICK("«Я давно не был в Сеуле»","'서울 간 지 오래됐어요'는?",
       "I haven't been to Seoul in a while.","I didn't go to Seoul since long time.",
       "Нужен Present Perfect с отрицанием и in a while; since long time — калька.",
       "현재완료 부정형 + in a while을 씁니다. since long time은 직역식 오류입니다."),
 ],
}

L[17] = {
 "key": ["remind"],
 "meaning": N("A reminds me of B — «A напоминает мне B», «при виде A я вспоминаю B»: из-за сходства или ассоциации. Подлежащее — то, что вызывает воспоминание, а не вы сами. Не путать с remind me to + глагол — «напомни мне сделать».",
   "A reminds me of B는 'A를 보니(들으니) B가 생각나요'라는 뜻으로, 닮았거나 연상될 때 씁니다. 주어는 내가 아니라 생각나게 만드는 대상입니다. remind me to + 동사원형(~하라고 알려 줘)과는 다릅니다."),
 "work": [
  E("This hospital reminds me of the one in Tashkent.","Эта больница напоминает мне ту, что в Ташкенте.","이 병원 보니까 타슈켄트 병원이 생각나요."),
  E("That reminds me, the dealer wants a new quote.","Кстати, вспомнил: дилер просит новое КП.","아, 그러고 보니 딜러가 견적 새로 달래요."),
  E("Her questions remind me of our first training in Brazil.","Её вопросы напоминают мне наше первое обучение в Бразилии.","그분 질문을 들으니 브라질에서 처음 했던 교육이 생각나요."),
  E("Can you remind me to call Lima tonight?","Напомните мне вечером позвонить в Лиму.","오늘 밤에 리마에 전화하라고 저한테 말해 줄래요?"),
 ],
 "life": [
  E("This soup reminds me of my mom's cooking.","Этот суп напоминает мне мамину готовку.","이 국 먹으니까 엄마가 해 주시던 음식이 생각나요."),
  E("My son reminds me of myself at his age.","Сын напоминает мне меня самого в его возрасте.","아들을 보면 제 어릴 때가 생각나요."),
  E("This weather reminds me of Tokyo in winter.","Эта погода напоминает мне Токио зимой.","이 날씨 보니까 겨울 도쿄가 생각나요."),
  E("Oh, that reminds me, we need milk.","О, кстати, надо купить молоко.","아, 그러고 보니 우유 사야 돼."),
 ],
 "dialogue": [
  D("A","How do you like the new office?","Как тебе новый офис?","새 사무실 어때요?"),
  D("B","It's nice. It reminds me of our office in Moscow.","Хороший. Напоминает наш офис в Москве.","좋아요. 모스크바 사무실 생각나네요."),
  D("A","Really? I've never been there.","Правда? Я там никогда не был.","그래요? 저는 거기 가 본 적 없어요."),
  D("B","Same big windows. Oh, that reminds me, I need to email them.","Такие же большие окна. О, кстати, мне нужно им написать.","창문이 똑같이 커요. 아, 그러고 보니 거기에 메일 보내야 돼요.", True),
 ],
 "notes": [
  N("Три конструкции: remind A of B — сходство/ассоциация; remind A to do — напомнить сделать; remind A about B — напомнить о событии: Remind me about the meeting.",
    "remind A of B는 '닮아서 생각나게 하다', remind A to do는 '~하라고 알려 주다', remind A about B는 '일정 등을 상기시키다'입니다."),
  N("Ошибка-калька: This remembers me of... remember — «помнить самому», а «напоминать» — remind.",
    "This remembers me of...는 흔한 실수입니다. remember는 '내가 기억하다'이고, '생각나게 하다'는 remind입니다."),
  N("That reminds me... — «кстати, вспомнил...»: удобный способ плавно сменить тему в разговоре.",
    "That reminds me...는 '아, 그러고 보니...'라는 뜻으로, 자연스럽게 화제를 바꿀 때 아주 유용합니다."),
 ],
 "quiz": [
  BUILD("Этот город напоминает мне Сеул.","이 도시 보니까 서울 생각나요.","This city reminds me of Seoul.",["remembers","to","about"]),
  PICK("«Это место напоминает мне Пусан»","'여기 보니까 부산 생각나요'는?",
       "This place reminds me of Busan.","This place remembers me of Busan.",
       "«Напоминать» — remind; remember значит «помнить».",
       "'생각나게 하다'는 remind이고, remember는 '기억하다'입니다."),
 ],
}

L[18] = {
 "key": ["kind of like"],
 "meaning": N("It's kind of like... — «это что-то вроде...», «это типа...»: объясняем новое через знакомое, сравниваем приблизительно. kind of смягчает сравнение — «не точно, но похоже». В быстрой речи звучит как kinda like.",
   "It's kind of like...는 '약간 ~ 같은 거예요'라는 뜻으로, 낯선 것을 익숙한 것에 빗대어 설명할 때 씁니다. kind of가 '정확히는 아니지만 비슷하다'는 느낌으로 비교를 부드럽게 해 줍니다. 빨리 말하면 kinda like처럼 들립니다."),
 "work": [
  E("Our mobile X-ray is kind of like a small clinic on wheels.","Наш мобильный рентген — это что-то вроде маленькой клиники на колёсах.","저희 이동형 엑스레이는 약간 바퀴 달린 작은 클리닉 같은 거예요."),
  E("A registration certificate is kind of like a passport for the device.","Регистрационное удостоверение — это что-то вроде паспорта аппарата.","등록증은 약간 장비 여권 같은 거예요."),
  E("Our dealer is kind of like our eyes and ears in Peru.","Наш дилер — это что-то вроде наших глаз и ушей в Перу.","딜러는 약간 페루에서 저희 눈과 귀 같은 존재예요."),
  E("Running the check-up center is kind of like running a small hospital.","Руководить центром чекапа — примерно как руководить небольшой больницей.","검진센터 운영은 약간 작은 병원 운영하는 거랑 비슷해요."),
 ],
 "life": [
  E("Pickleball is kind of like tennis, but smaller.","Пиклбол — это что-то вроде тенниса, только поменьше.","피클볼은 약간 작은 테니스 같은 거예요."),
  E("Okonomiyaki is kind of like a Japanese pancake.","Окономияки — это что-то вроде японского блина.","오코노미야키는 약간 일본식 부침개 같은 거예요."),
  E("This gym class is kind of like boot camp.","Это занятие в зале — что-то вроде армейской муштры.","이 운동 수업은 약간 군대 훈련 같아요."),
  E("Shopping with the kids is kind of like a workout.","Шопинг с детьми — это почти как тренировка.","애들 데리고 쇼핑하는 건 약간 운동하는 거랑 비슷해요."),
 ],
 "dialogue": [
  D("A","So what does a flat panel detector do?","Так что делает плоскопанельный детектор?","그럼 평판 디텍터는 뭘 하는 거예요?"),
  D("B","It's kind of like the film in an old camera.","Это что-то вроде плёнки в старом фотоаппарате.","약간 옛날 카메라의 필름 같은 거예요."),
  D("A","Oh, so it captures the image?","А, то есть он делает снимок?","아, 그러니까 이미지를 잡는 거네요?"),
  D("B","Exactly. It's kind of like digital film for X-rays.","Именно. Это что-то вроде цифровой плёнки для рентгена.","맞아요. 약간 엑스레이용 디지털 필름 같은 거예요.", True),
 ],
 "notes": [
  N("После kind of like — существительное или -ing: kind of like a pancake, kind of like being on vacation. Просто kind of + прилагательное — «немного»: kind of tired.",
    "kind of like 뒤에는 명사나 -ing가 옵니다. kind of + 형용사는 '좀, 약간'이라는 뜻입니다(kind of tired)."),
  N("kind of = sort of, оба разговорные. В письме или на официальной презентации лучше similar to... или something like...",
    "kind of와 sort of는 같은 뜻의 구어체입니다. 글이나 공식 발표에서는 similar to...나 something like...가 좋습니다."),
  N("It's like... без kind of звучит прямее и увереннее. kind of добавляет «примерно, не придирайтесь к точности» — удобно, когда объясняете клиенту сложное оборудование.",
    "kind of 없이 It's like...라고 하면 더 단정적으로 들립니다. kind of를 넣으면 '대략 그런 느낌'이라는 뉘앙스가 생겨 복잡한 장비를 설명할 때 유용합니다."),
 ],
 "quiz": [
  BUILD("Это что-то вроде пельменей, только больше.","약간 만두 같은 건데 더 커요.","It's kind of like dumplings, but bigger.",["kinds","as","more"]),
  PICK("«Это что-то вроде маленького автобуса»","'약간 작은 버스 같은 거예요'는?",
       "It's kind of like a small bus.","It's kind like a small bus.",
       "Устойчивое сочетание — kind of like, of не выпадает.",
       "kind of like에서 of를 빼면 안 됩니다."),
 ],
}

L[19] = {
 "key": ["never"],
 "meaning": N("I've never + p.p. + so/such... — «никогда ещё не (видел) такого...», «впервые вижу настолько...»: так подчёркивают, что опыт рекордный. so + прилагательное (so tired), such (a) + прилагательное + существительное (such a long flight), в разговоре ещё this + прилагательное (this nervous).",
   "I've never + p.p. + so/such...는 '이렇게 ~한 건 처음이에요'라는 뜻으로, 지금까지 겪은 것 중 최고라는 걸 강조할 때 씁니다. 형용사만 올 때는 so(so tired), 명사가 붙으면 such (a) + 형용사 + 명사(such a long flight)를 씁니다. 구어로는 this + 형용사(this nervous)도 많이 씁니다."),
 "work": [
  E("I've never seen such a long tender document.","Я ещё не видел такой длинной тендерной документации.","이렇게 긴 입찰 서류는 처음 봐요."),
  E("I've never had such a tough negotiation.","У меня ещё не было таких тяжёлых переговоров.","이렇게 힘든 협상은 처음이에요."),
  E("We've never shipped so many detectors in one month.","Мы ещё никогда не отгружали столько детекторов за месяц.","한 달에 디텍터를 이렇게 많이 보낸 건 처음이에요."),
  E("I've never been this nervous before a presentation.","Я никогда так не волновался перед презентацией.","발표 전에 이렇게 긴장한 건 처음이에요."),
 ],
 "life": [
  E("I've never eaten such good sushi.","Таких вкусных суши я ещё не ел.","이렇게 맛있는 초밥은 처음 먹어 봐요."),
  E("I've never seen so much snow in Seoul.","Я никогда не видел в Сеуле столько снега.","서울에 눈이 이렇게 많이 온 건 처음 봐요."),
  E("My son has never been so excited about school.","Сын ещё никогда так не радовался школе.","아들이 학교를 이렇게 좋아한 건 처음이에요."),
  E("I've never felt this tired after a workout.","Я ещё никогда так не уставал после тренировки.","운동하고 이렇게 피곤한 건 처음이에요."),
 ],
 "dialogue": [
  D("A","How was the hospital in Seoul?","Как тебе больница в Сеуле?","서울 병원은 어땠어요?"),
  D("B","Amazing. I've never seen such a modern radiology department.","Потрясающе. Никогда не видел такого современного отделения радиологии.","대단했어요. 이렇게 최신식 영상의학과는 처음 봤어요."),
  D("A","Did the doctors like our equipment?","Врачам понравилось наше оборудование?","의사들이 우리 장비 좋아했어요?"),
  D("B","They loved it. I've never had such an easy demo.","Очень. У меня никогда не было такой лёгкой демонстрации.","엄청 좋아했어요. 이렇게 수월한 데모는 처음이었어요.", True),
 ],
 "notes": [
  N("so — с прилагательным без существительного: never been so tired. such (a) — когда есть существительное: such a long flight, such good coffee. this — разговорный вариант: never felt this nervous.",
    "명사 없이 형용사만 오면 so(never been so tired), 명사가 있으면 such (a)(such a long flight, such good coffee)를 씁니다. this + 형용사는 구어체입니다."),
  N("Типичная ошибка: so beautiful city ✗ → such a beautiful city ✓. С количеством — so many / so much: so many people, so much snow.",
    "so beautiful city는 틀리고 such a beautiful city가 맞습니다. 양을 말할 때는 so many / so much를 씁니다(so many people, so much snow)."),
  N("Тот же смысл через превосходную степень: This is the best... I've ever... / That's the longest flight I've ever taken.",
    "최상급으로도 같은 뜻을 말할 수 있습니다. This is the best... I've ever...처럼요."),
 ],
 "quiz": [
  BUILD("Я никогда не видел такого огромного аэропорта.","이렇게 큰 공항은 처음 봐요.","I've never seen such a huge airport.",["so","ever","an"]),
  PICK("«Никогда не видел такой большой больницы»","'이렇게 큰 병원은 처음 봐요'는?",
       "I've never seen such a big hospital.","I've never seen so big hospital.",
       "Перед прилагательным с существительным нужно such a, а не so.",
       "형용사 + 명사 앞에는 so가 아니라 such a를 씁니다."),
 ],
}

L[20] = {
 "key": ["by now"],
 "meaning": N("must be ... by now — «наверное, уже (где-то / в каком-то состоянии)»: прикидываем, что сейчас происходит, исходя из прошедшего времени. После must be — место, прилагательное или -ing; если действие уже завершилось — must have + p.p. by now. by now = «к этому моменту».",
   "must be ... by now는 '지금쯤 ~겠네요'라는 뜻으로, 시간이 지난 걸 따져서 지금 상황을 짐작할 때 씁니다. must be 뒤에는 장소, 형용사, -ing가 오고, 이미 끝났을 일이라면 must have + p.p. by now를 씁니다. by now는 '지금쯤(이면)'이라는 뜻입니다."),
 "work": [
  E("The shipment must be in Almaty by now.","Груз, наверное, уже в Алматы.","화물이 지금쯤 알마티에 도착했겠네요."),
  E("It's 9 a.m. in São Paulo. They must be at the office by now.","В Сан-Паулу девять утра. Они, наверное, уже в офисе.","상파울루는 아침 9시니까 지금쯤 다들 사무실에 있겠네요."),
  E("The engineer must be finishing the installation by now.","Инженер, наверное, уже заканчивает монтаж.","엔지니어가 지금쯤 설치 마무리하고 있겠네요."),
  E("The dealer must have read our offer by now.","Дилер, наверное, уже прочитал наше предложение.","딜러가 지금쯤 우리 제안서 읽었겠네요."),
 ],
 "life": [
  E("The kids must be asleep by now.","Дети, наверное, уже спят.","애들 지금쯤 자고 있겠네요."),
  E("The pizza must be cold by now.","Пицца, наверное, уже остыла.","피자 지금쯤 다 식었겠네요."),
  E("My wife must be home by now.","Жена, наверное, уже дома.","아내가 지금쯤 집에 도착했겠네요."),
  E("The cherry blossoms in Tokyo must be out by now.","В Токио, наверное, уже цветёт сакура.","도쿄는 지금쯤 벚꽃이 피었겠네요."),
 ],
 "dialogue": [
  D("A","Did Sergei leave for the airport?","Сергей уехал в аэропорт?","세르게이 공항으로 출발했어요?"),
  D("B","Yes, two hours ago. He must be at the gate by now.","Да, два часа назад. Наверное, уже у выхода на посадку.","네, 두 시간 전에요. 지금쯤 탑승구에 있겠네요."),
  D("A","Good. The flight to Bishkek leaves at six.","Хорошо. Рейс в Бишкек в шесть.","다행이네요. 비슈케크행 비행기가 6시에 떠요."),
  D("B","Then he must be boarding by now.","Тогда он, наверное, уже садится в самолёт.","그럼 지금쯤 탑승하고 있겠네요.", True),
 ],
 "notes": [
  N("must be — о состоянии сейчас: He must be there by now. must have + p.p. — о завершённом действии: He must have arrived by now.",
    "must be는 지금의 상태(He must be there by now), must have + p.p.는 이미 끝난 일(He must have arrived by now)을 짐작합니다."),
  N("should be ... by now — «по плану уже должно быть»: The package should be here by now — часто с намёком «а его всё нет».",
    "should be ... by now는 '예정대로라면 지금쯤 ~해야 한다'는 뜻으로, '그런데 아직 아니네'라는 불만이 담기기도 합니다."),
  N("by now — «к этому времени», не путать с until now — «до сих пор». Для прошлого или будущего — by then.",
    "by now는 '지금쯤(이면)'이고 until now(지금까지)와는 다릅니다. 과거나 미래 시점이면 by then을 씁니다."),
 ],
 "quiz": [
  BUILD("Они, наверное, уже в отеле.","지금쯤 호텔에 있겠네요.","They must be at the hotel by now.",["until","have","been"]),
  PICK("«Она, наверное, уже на работе»","'지금쯤 회사에 있겠네요'는?",
       "She must be at work by now.","She must be at work until now.",
       "«К этому моменту» — by now; until now значит «до сих пор».",
       "'지금쯤'은 by now이고, until now는 '지금까지'라는 뜻입니다."),
 ],
}
