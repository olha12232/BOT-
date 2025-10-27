import telebot
from telebot import types
bot: telebot = telebot.TeleBot("6855894223:AAEyaY9ShEQvGAGvd3SoRcA05AvgDOmVeNw")
markup = types.ReplyKeyboardMarkup(row_width=3, resize_keyboard=True)
itembtn1 = types.KeyboardButton('/Start')
itembtn2 = types.KeyboardButton('/Courses')
markup.add(itembtn1, itembtn2)
itembtn3 = types.KeyboardButton('/Thanks')
itembtn4 = types.KeyboardButton('/Help')
itembtn5 = types.KeyboardButton('/Data')
itembtn6 = types.KeyboardButton('/GhatGPT')
markup.add(itembtn3, itembtn4, itembtn5,itembtn6)
@bot.message_handler(commands=['GhatGPT'])
def send_welcome(message):
    bot.reply_to(message, 'https://t.me/chatgpt_friend_bot', reply_markup=markup)
    bot.reply_to(message,'Доступ до штучного інтелекту GhatGPT!!!')
    bot.reply_to(message, 'І безкоштовний курс з його вивчення!')
    bot.reply_to(message, 'https://codefinity.com/courses/v2/25328d71-183b-406e-9c29-d45129ed8108/3f95161e-5855-47e0-ba29-d7e903b8305f/5728f1ee-ff07-489a-99b7-60bfc634752f')
@bot.message_handler(commands=['Data'])
def send_welcome(message):
    bot.reply_to(message, 'https://codefinity.com/courses/projects/e540802b-03ee-4454-b464-325d1131465b', reply_markup=markup)
    bot.reply_to(message,'Data science проект безкоштовно доступний всім українцям.')
    bot.reply_to(message, 'https://dev.ua/news/kursy-vid-sodefinity-1703583919')
@bot.message_handler(commands=['Thanks'])
def send_welcome(message):
    bot.reply_to(message,'Завжди до ваших послуг!', reply_markup=markup)
    bot.reply_to(message,'Хочете, оцінити бота? Натисніть на посиланя внизу.І приєднайся до групи МООС. Будь ласка не натискай /endpoll', reply_markup=markup)
    bot.reply_to(message,'Хочете, оцінити бота? Натисніть на посиланя внизу.І приєднайся до каналу Моос masters.', reply_markup=markup)
    bot.reply_to(message,'https://t.me/+SSWlbhGqfkMzOWIy', reply_markup=markup)
    bot.reply_to(message,'Якщо не хочете переходити в групу або канал, натисни нижче !', reply_markup=markup)
    bot.reply_to(message,'https://strawpoll.com/polls/jVyGJwNXKZ7', reply_markup=markup)
@bot.message_handler(commands=['Help'])
def send_welcome(message):
    bot.reply_to(message, "Друже, перевір, чи ти правильно ввів назву дисципліни. Пам'ятай, що між словами має бути тільки один пропуск. \n Інтерактивною кнопкою після кожної назви дисципліни є перше слово після / (наприклад,  /information). \n Натисни iнтерактивну кнопку /Courses.", reply_markup=markup)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message,"Привіт, любий друже! \n Я допоможу ознайомитися з відкритими онлайн-курсами до навчальних дисциплін. \nВибери назву дисципліни із запропонованого списку. Натисни на інтерактивну кнопку після назви дисципліни. \nІнтерактивною кнопкою для кожної  дисципліни є перше слово після / наприклад, /information. \n Якщо такої можливості немає, скопіюй назву дисципліни або просто вдрукуй її в поле свого повідомлення. \n Якщо онлайн-курси не з'являються, натисни /help або введи: допомога ", reply_markup=markup)
    bot.reply_to(message, "1.Міжнародне інформаційне співробітництво або натисни\n  /information ", reply_markup=markup)
    bot.reply_to(message, "2.Інтелектуальна власність або натисни\n  /Intellectual  ", reply_markup=markup)
    bot.reply_to(message, "3.Правове регулювання інформаційної діяльності або натисни\n /law", reply_markup=markup)
    bot.reply_to(message, "4.Цифрові маркетингові комунікації у соціальних мережах або натисни\n  /digital", reply_markup=markup)
    bot.reply_to(message, "5.Системи управління електронним документообігом та електронними архівами  або натисни\n  /arxiv", reply_markup=markup)
    bot.reply_to(message, "6.Наукометрія та інфометрія або натисни \n  /science", reply_markup=markup)
    bot.reply_to(message, "7.Психологія самоефективності або натисни \n /psychology", reply_markup=markup)
    bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Catalogue або введи: (каталог). \n Якщо курси не відображаються, натисни /help або введи: (допомога). \n Кнопки доступні і після /інтерактивна кнопка, і в кнопковому меню (правий нижній квадрат на стрічці вводу, зліва від позначки мікрофона).", reply_markup=markup)
@bot.message_handler(commands=['Courses'])
def send_welcome(message):
    bot.reply_to(message, "Привіт, введи або натисни!\n")
    bot.reply_to(message, "1.Міжнародне інформаційне співробітництво або натисни\n  /information ", reply_markup=markup)
    bot.reply_to(message, "2.Інтелектуальна власність або натисни\n  /Intellectual  ", reply_markup=markup)
    bot.reply_to(message, "3.Правове регулювання інформаційної діяльності  або натисни\n  /law", reply_markup=markup)
    bot.reply_to(message, "4.Цифрові маркетингові комунікації у соціальних мережах або натисни\n  /digital", reply_markup=markup)
    bot.reply_to(message, "5.Системи управління електронним документообігом та електронними архівами  або натисни\n  /arxiv", reply_markup=markup)
    bot.reply_to(message, "6.Наукометрія та інфометрія або натисни \n  /science", reply_markup=markup)
    bot.reply_to(message, "7.Психологія самоефективності або натисни \n /psychology", reply_markup=markup)
@bot.message_handler(commands=['Start'])
def send_welcome(message):
    bot.reply_to(message,"Привіт, любий друже! \n Я допоможу ознайомитися з відкритими онлайн-курсами до навчальних дисциплін. \n  Вибери назву дисципліни із запропонованого списку, натиснувши на кнопку /Courses /. Натисни на інтерактивну кнопку після назви дисципліни. \nІнтерактивною кнопкою для кожної  дисципліни є перше слово після /. Наприклад, /information. \n Якщо такої можливості немає, скопіюй назву дисципліни або просто вдрукуй її в поле свого повідомлення. \n . Інтерактивна кнопка Меню доступна в правому нижньому куті стрічки вводу . \n Якщо онлайн-курси не з'являються, натисни /help або введи: (допомога) ", reply_markup=markup)
    bot.reply_to(message, "Вибери назву дисципліни із запропонованого списку, натиснувши на кнопку / Courses /.Натисни на інтерактивну кнопку після назви дисципліни. \nІнтерактивною кнопкою для кожної дисципліни є перше слово після /.Наприклад, /information. \n Якщо такої можливості немає, скопіюй назву дисципліни або просто вдрукуй її в поле свого повідомлення. \n . Інтерактивна кнопка Меню доступна в правому нижньому куті стрічки вводу . \n Якщо онлайн-курси не з'являються, натисни /help або введи: (допомога) ", reply_markup=markup)
    bot.reply_to(message, "Щоб замінити кнопкове меню на клавіатуру натисни на квадрат у правому кутку стрічки введення", reply_markup=markup)
    bot.reply_to(message, "1.Міжнародне інформаційне співробітництво або натисни\n  /information ", reply_markup=markup)
    bot.reply_to(message, "2.Інтелектуальна власність або натисни\n  /Intellectual  ", reply_markup=markup)
    bot.reply_to(message, "3.Правове регулювання інформаційної діяльності  або натисни\n  /law", reply_markup=markup)
    bot.reply_to(message, "4.Цифрові маркетингові комунікації у соціальних мережах\n  /digital", reply_markup=markup)
    bot.reply_to(message, "5.Системи управління електронним документообігом та електронними архівами  або натисни\n  /arxiv", reply_markup=markup)
    bot.reply_to(message, "6.Наукометрія та інфометрія або натисни \n  /science",reply_markup=markup)
    bot.reply_to(message, "7.Психологія самоефективності або натисни \n /psychology", reply_markup=markup)
    bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Catalogue. \n Якщо курси не відображаються, натисни /help. \n Кнопки доступні і після /інтерактивна кнопка, і в кнопковому меню (правий нижній квадрат на стрічці вводу, зліва від позначки мікрофона).", reply_markup=markup)
@bot.message_handler(commands=['help'])
def send_welcome(message):
    bot.reply_to(message, "Друже, перевір, чи ти правильно ввів назву дисципліни. Пам'ятай, що між словами має бути тільки один пропуск. \n Інтерактивною кнопкою після кожної назви дисципліни є перше слово після / (наприклад,  /information). \n Натисни iнтерактивну кнопку /Courses.", reply_markup=markup)
@bot.message_handler(commands=['information'])
def send_welcome(message):
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:AH+Eng_CD101+2020_T1")
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:Prometheus+ENG103+2016_T1 ")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога). \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо, більше немає запитів до бота, натисни клавішу \n /Thanks !Можете просто написати боту : Дякую!")
@bot.message_handler(commands=['Intellectual'])
def send_welcome(message):
        bot.reply_to(message, "https://www.udemy.com/course/intellectual-property-inventors-entrepreneurs-creators/learn/lecture/5620130?start=0#overview")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога). \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо, більше немає запитів до бота, натисни клавішу \n /Thanks !Можете просто написати боту : Дякую!")
@bot.message_handler(commands=['law'])
def send_welcome(message):
    bot.reply_to(message, "https://osvita.diia.gov.ua/courses/digital-lawyers")
    bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога). \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо, більше немає запитів до бота, натисни клавішу \n /Thanks !Можете просто написати боту : Дякую!")
@bot.message_handler(commands=['digital'])
def send_welcome(message):
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:Prometheus+SMM_F101+2023_T1")
        bot.reply_to(message, "https://www.mooc-list.com/course/interview-preparation-guide-social-media-marketing-eduonix")
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:Illinois+DMMS101+2023_T3")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога). \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо, більше немає запитів до бота, натисни клавішу \n /Thanks !Можете просто написати боту : Дякую!")
@bot.message_handler(commands=['arxiv'])
def send_welcome(message):
    bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:IRF+PM101+2017_T1")
    bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога). \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо, більше немає запитів до бота, натисни клавішу \n /Thanks !Можете просто написати боту : Дякую!")
@bot.message_handler(commands=['science'])
def send_welcome(message):
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:UKMA+SCDA101+2020_T1")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога). \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо, більше немає запитів до бота, натисни клавішу \n /Thanks !Можете просто написати боту : Дякую!")
@bot.message_handler(commands=['psychology'])
def send_welcome(message):
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:KUBG+Psy101+2014_T1")
        bot.reply_to(message, "Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога).")

def echo_all(message):
    if message.video == message.video  :
        bot.reply_to(message,"Сool! Відео - це круто, але я працюю тільки з назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: True, content_types=["sticker"])
def echo_all(message):
    if message.sticker == message.sticker:
        bot.reply_to(message,"Сool! Стікер - це круто, але я працюю тільки з назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: True, content_types=["animation"])
def echo_all(message):
    if message.animation == message.animation:
        bot.reply_to(message,"Сool! Gif is beautiful! Gif - це круто, але я працюю тільки з назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: True, content_types=["pinned_message"])
def echo_all(message):
    if message.pinned_message == message.pinned_message:
        bot.reply_to(message,"Сool! Месидж - це круто, але я працюю тільки з назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: True, content_types=["photo"])
def echo_all(message):
    if message.photo == message.photo:
        bot.reply_to(message,"Cool! Я зацінив фоточки, але я працюю тільки з назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: True, content_types=["audio"])
def echo_all(message):
    if message.audio == message.audio:
        bot.reply_to(message, "Сool! Круте авдіо, але я працюю тільки з назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: True, content_types=["voice"])
def echo_all(message):
    if message.voice == message.voice:
        bot.reply_to(message,"Чудовий голос, але я працюю тільки з друкованими назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: True, content_types=["video_note"])
def echo_all(message):
    if message.video_note == message.video_note:
        bot.reply_to(message, "Сool! Гарно виглядаєш! Відео - це круто, але я працюю тільки з назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: True, content_types=["document"])
def echo_all(message):
    if message.document == message.document:
        bot.reply_to(message,"Сool! Документ - це круто, але я працюю тільки з назвами дисциплін. Натисни кнопку  /start")
@bot.message_handler(func=lambda message: message.text.lower())
def echo_all(message):
    if message.text.lower() == "Міжнародне інформаційне співробітництво":
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:AH+Eng_CD101+2020_T1")
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:Prometheus+ENG103+2016_T1 ")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога)." )
    elif message.text.lower() == "Інтелектуальна власність":
        bot.reply_to(message,"https://www.udemy.com/course/intellectual-property-inventors-entrepreneurs-creators/learn/lecture/5620130?start=0#overview")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses. \n Якщо курси не відображаються, натисни /help. \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо більше немає запитів до бота, натисни клавішу \n /Thanks !")
    elif message.text.lower() == "Правове регулювання інформаційної діяльності":
        bot.reply_to(message, "https://osvita.diia.gov.ua/courses/digital-lawyers")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses. \n Якщо курси не відображаються, натисни /help. \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо більше немає запитів до бота, натисни клавішу \n /Thanks !")
    elif message.text.lower() == "Цифрові маркетингові комунікації у соціальних мережах":
        bot.reply_to(message, "https://courses.prometheus.org.ua/courses/Prometheus/MOOC101/2016_T1/about")
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:Prometheus+SMM_F101+2023_T1")
        bot.reply_to(message,"https://www.mooc-list.com/course/interview-preparation-guide-social-media-marketing-eduonix")
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:Illinois+DMMS101+2023_T3")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses. \n Якщо курси не відображаються, натисни /help. \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо більше немає запитів до бота, натисни клавішу \n /Thanks !")
    elif message.text.lower() == "Системи управління електронним документообігом та електронними архівами":
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:IRF+PM101+2017_T1")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses. \n Якщо курси не відображаються, натисни /help. \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо більше немає запитів до бота, натисни клавішу \n /Thanks !")
    elif message.text.lower() == "Наукометрія та інфометрія":
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:UKMA+SCDA101+2020_T1")
        bot.reply_to(message,"Бажаєш вибрати інший курс, натисни \n /Courses. \n Якщо курси не відображаються, натисни /help. \n Кнопки доступні і після /інтерактивна кнопка, і в меню (правий нижній квадрат на стрічці вводу). \n Якщо більше немає запитів до бота, натисни клавішу \n /Thanks !")
    elif message.text.lower() == "Психологія самоефективності":
        bot.reply_to(message, "https://prometheus.org.ua/course/course-v1:KUBG+Psy101+2014_T1")
        bot.reply_to(message, "Бажаєш вибрати інший курс, натисни \n /Courses або введи:(курси) . \n Якщо курси не відображаються, натисни \n /help або введи:(допомога). ")
    elif message.text.lower() == "дякую":
        bot.reply_to(message, "Завжди до Ваших послуг!")
    elif message.text.lower() == "допомога":
        bot.reply_to(message, "Друже, перевір, чи ти правильно ввів назву дисципліни. Пам'ятай, що між словами має бути тільки один пропуск. \n Інтерактивною кнопкою після кожної назви дисципліни є перше слово після / (наприклад,  /information). \n Натисни iнтерактивну кнопку /Courses.")
    elif message.text.lower() == "каталог":
        bot.reply_to(message,'Google gatalogue')
    elif message.text.lower() == "курси":
        bot.reply_to(message,"Привіт, любий друже ! \n Я допоможу ознайомитися з відкритими онлайн-курсами до навчальних дисциплін. \n  Вибери назву дисципліни із запропонованого списку. Натисни на інтерактивну кнопку після назви дисципліни. \nІнтерактивною кнопкою для кожної  дисципліни є перше слово після / (наприклад, /information). \n Якщо такої можливості немає, скопіюй назву дисципліни або просто вдрукуй її в поле свого повідомлення. \n Щоб перейти на e-версію каталога на Google Диску, скористайся кнопкою в меню /Catalogue або введи :(каталог). Інтерактивна кнопка Меню доступна в правому нижньому куті стрічки вводу. \n Якщо онлайн-курси не з'являються, натисни /help або введи: (допомога) ",reply_markup=markup)
        bot.reply_to(message,"Щоб замінити кнопкове меню на клавіатуру натисни на квадрат у правому кутку стрічки введення",reply_markup=markup)
        bot.reply_to(message, "1.Міжнародне інформаційне співробітництво або натисни\n  /information ",reply_markup=markup)
        bot.reply_to(message, "2.Інтелектуальна власність або натисни\n  /Intellectual  ", reply_markup=markup)
        bot.reply_to(message, "3.Правове регулювання інформаційної діяльності  або натисни\n  /law",reply_markup=markup)
        bot.reply_to(message, "4.Цифрові маркетингові комунікації у соціальних мережах\n  /digital",reply_markup=markup)
        bot.reply_to(message,"5.Системи управління електронним документообігом та електронними архівами  або натисни\n  /arxiv", reply_markup=markup)
        bot.reply_to(message, "6.Наукометрія та інфометрія або натисни \n  /science", reply_markup=markup)
        bot.reply_to(message, "7.Психологія самоефективності або натисни \n /psychology", reply_markup=markup)

    elif message.text.lower() == "старт":
        bot.reply_to(message,"Привіт, любий друже ! \n Я допоможу ознайомитися з відкритими онлайн-курсами до навчальних дисциплін. \n  Вибери назву дисципліни із запропонованого списку. Натисни на інтерактивну кнопку після назви дисципліни. \nІнтерактивною кнопкою для кожної  дисципліни є перше слово після / (наприклад, /information). \n Якщо такої можливості немає, скопіюй назву дисципліни або просто вдрукуй її в поле свого повідомлення. \n Щоб перейти на e-версію каталога на Google Диску, скористайся кнопкою в меню /Catalogue або введи :(каталог). Інтерактивна кнопка Меню доступна в правому нижньому куті стрічки вводу. \n Якщо онлайн-курси не з'являються, натисни /help або введи: (допомога) ", reply_markup=markup)
        bot.reply_to(message,"Щоб замінити кнопкове меню на клавіатуру натисни на квадрат у правому кутку стрічки введення",reply_markup=markup)
        bot.reply_to(message, "1.Міжнародне інформаційне співробітництво або натисни\n  /information ",reply_markup=markup)
        bot.reply_to(message, "2.Інтелектуальна власність або натисни\n  /Intellectual  ", reply_markup=markup)
        bot.reply_to(message, "3.Правове регулювання інформаційної діяльності  або натисни\n  /law",reply_markup=markup)
        bot.reply_to(message, "4.Цифрові маркетингові комунікації у соціальних мережах\n  /digital",reply_markup=markup)
        bot.reply_to(message,"5.Системи управління електронним документообігом та електронними архівами  або натисни\n  /arxiv",reply_markup=markup)
        bot.reply_to(message, "6.Наукометрія та інфометрія або натисни \n  /science", reply_markup=markup)
        bot.reply_to(message, "7.Психологія самоефективності або натисни \n /psychology", reply_markup=markup)

    elif message.text.lower() == message.text.lower():
        bot.reply_to(message,"Щоб вибрати інший курс, натисни кнопку \n /start або введи:(старт). \n Якщо курси не відображаються, натисни \n /help або введи:(допомога)")
bot.polling()
