/* Gold Tally International: My Gold Vault.
 * Five questions per piece, local units, live valuation, and a personal dashboard.
 * Data stays in the browser until the person signs in; then it syncs to Supabase (row level security: own rows only).
 */
(function () {
  var GT = window.GT, C = GT.CONST;
  var SB_URL = "https://nrqiuyacbogixfnesjbv.supabase.co";
  var SB_KEY = "sb_publishable_mBji78-f6G3AkwU5WhJhaQ_XwLSfEAN";
  var root = document.getElementById("vault");
  if (!root) return;
  var $ = function (s, r) { return (r || root).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || root).querySelectorAll(s)); };

  /* ---------------- translations ---------------- */
  var L = ["bn", "hi", "ur", "ar", "fa", "tr", "id", "ms", "zh", "es", "fr", "pt", "ru", "de"];
  function T(en, list) { var o = { en: en }; L.forEach(function (l, i) { if (list[i]) o[l] = list[i]; }); return o; }
  var V = {
    title: T("My Gold Vault", ["আমার Gold ভল্ট", "मेरा Gold खज़ाना", "میرا Gold خزانہ", "خزنة Gold الخاصة بي", "گاوصندوق Gold من", "Gold Kasam", "Brankas Gold Saya", "Peti Gold Saya", "我的 Gold 保险库", "Mi bóveda de Gold", "Mon coffre Gold", "Meu cofre de Gold", "Мой сейф Gold", "Mein Gold-Tresor"]),
    sub: T("Add each piece of gold you own. See what it is worth today, piece by piece and in total.", ["আপনার প্রতিটি Gold-এর গহনা যোগ করুন। আজ প্রতিটির দাম আর মোট মূল্য দেখুন।", "अपने हर Gold के गहने को जोड़ें। देखें आज हर एक की और कुल कितनी कीमत है।", "اپنے ہر Gold کے زیور کو شامل کریں۔ دیکھیں آج ہر ایک کی اور کل کتنی قیمت ہے۔", "أضف كل قطعة Gold تملكها. اعرف قيمتها اليوم، قطعةً قطعة وإجمالًا.", "هر تکه Gold خود را اضافه کنید. ارزش امروز هر تکه و مجموع را ببینید.", "Sahip olduğunuz her Gold parçasını ekleyin. Bugünkü değerini tek tek ve toplamda görün.", "Tambahkan setiap perhiasan Gold Anda. Lihat nilainya hari ini, per keping dan total.", "Tambah setiap barang Gold anda. Lihat nilainya hari ini, satu demi satu dan keseluruhan.", "添加您拥有的每件 Gold，查看每件和总计的今日价值。", "Añade cada pieza de Gold que tienes. Mira cuánto vale hoy, pieza por pieza y en total.", "Ajoutez chaque pièce de Gold que vous possédez. Voyez sa valeur aujourd'hui, pièce par pièce et au total.", "Adicione cada peça de Gold que você tem. Veja quanto vale hoje, peça por peça e no total.", "Добавьте каждое изделие из Gold. Узнайте его стоимость сегодня, по отдельности и в сумме.", "Fügen Sie jedes Goldstück hinzu. Sehen Sie den heutigen Wert, einzeln und gesamt."]),
    add: T("Add a piece of gold", ["Gold-এর গহনা যোগ করুন", "Gold का गहना जोड़ें", "Gold کا زیور شامل کریں", "أضف قطعة Gold", "افزودن تکه Gold", "Gold parçası ekle", "Tambah Gold", "Tambah Gold", "添加 Gold", "Añadir una pieza de Gold", "Ajouter une pièce de Gold", "Adicionar uma peça de Gold", "Добавить изделие из Gold", "Goldstück hinzufügen"]),
    try_ex: T("See an example", ["উদাহরণ দেখুন", "उदाहरण देखें", "مثال دیکھیں", "شاهد مثالًا", "دیدن نمونه", "Örneği gör", "Lihat contoh", "Lihat contoh", "查看示例", "Ver un ejemplo", "Voir un exemple", "Ver um exemplo", "Посмотреть пример", "Beispiel ansehen"]),
    total: T("Your gold is worth", ["আপনার Gold-এর মোট মূল্য", "आपके Gold की कुल कीमत", "آپ کے Gold کی کل مالیت", "قيمة Gold الخاص بك", "ارزش Gold شما", "Gold'unuzun değeri", "Nilai Gold Anda", "Nilai Gold anda", "您的 Gold 价值", "Tu Gold vale", "Votre Gold vaut", "Seu Gold vale", "Ваш Gold стоит", "Ihr Gold ist wert"]),
    at_shop: T("at today's shop price", ["আজকের দোকানের দামে", "आज के दुकान भाव पर", "آج کے دکان کے نرخ پر", "بسعر المحلات اليوم", "به قیمت امروز بازار", "bugünkü kuyumcu fiyatıyla", "dengan harga toko hari ini", "pada harga kedai hari ini", "按今日店铺价格", "al precio de tienda de hoy", "au prix boutique du jour", "ao preço de loja de hoje", "по сегодняшней цене в магазине", "zum heutigen Ladenpreis"]),
    at_intl: T("at today's international price", ["আজকের আন্তর্জাতিক দামে", "आज के अंतरराष्ट्रीय भाव पर", "آج کی بین الاقوامی قیمت پر", "بالسعر العالمي اليوم", "به قیمت جهانی امروز", "bugünkü uluslararası fiyatla", "dengan harga internasional hari ini", "pada harga antarabangsa hari ini", "按今日国际价格", "al precio internacional de hoy", "au prix international du jour", "ao preço internacional de hoje", "по сегодняшней мировой цене", "zum heutigen Weltmarktpreis"]),
    pure: T("Pure gold", ["খাঁটি Gold", "शुद्ध Gold", "خالص Gold", "Gold خالص", "Gold خالص", "Saf Gold", "Gold murni", "Gold tulen", "纯 Gold", "Gold puro", "Gold pur", "Gold puro", "Чистый Gold", "Reines Gold"]),
    pieces: T("pieces", ["টি গহনা", "गहने", "زیورات", "قطع", "تکه", "parça", "keping", "barang", "件", "piezas", "pièces", "peças", "изделий", "Stücke"]),
    q1: T("What is it?", ["এটি কী?", "यह क्या है?", "یہ کیا ہے؟", "ما هذه القطعة؟", "این چیست؟", "Bu nedir?", "Apa ini?", "Apakah ini?", "这是什么？", "¿Qué es?", "Qu'est-ce que c'est ?", "O que é?", "Что это?", "Was ist es?"]),
    q2: T("How much does it weigh?", ["ওজন কত?", "इसका वज़न कितना है?", "اس کا وزن کتنا ہے؟", "كم وزنها؟", "وزنش چقدر است؟", "Ağırlığı ne kadar?", "Berapa beratnya?", "Berapa beratnya?", "它有多重？", "¿Cuánto pesa?", "Combien pèse-t-il ?", "Quanto pesa?", "Сколько весит?", "Wie viel wiegt es?"]),
    q3: T("What karat is it?", ["কত ক্যারেট?", "कितने कैरेट का है?", "کتنے قیراط کا ہے؟", "ما عيارها؟", "عیار آن چند است؟", "Kaç ayar?", "Berapa karatnya?", "Berapa karat?", "多少K？", "¿De cuántos quilates?", "Quel carat ?", "Quantos quilates?", "Какая проба?", "Wie viel Karat?"]),
    q4: T("Does it have stones?", ["এতে কি পাথর আছে?", "क्या इसमें पत्थर हैं?", "کیا اس میں پتھر ہیں؟", "هل فيها أحجار؟", "سنگ دارد؟", "Taşı var mı?", "Apakah ada batunya?", "Adakah ia berbatu?", "有宝石吗？", "¿Tiene piedras?", "A-t-il des pierres ?", "Tem pedras?", "Есть ли камни?", "Hat es Steine?"]),
    q5: T("When did you get it?", ["কবে পেয়েছেন বা কিনেছেন?", "यह कब लिया था?", "یہ کب لیا تھا؟", "متى حصلت عليها؟", "کی آن را گرفتید؟", "Ne zaman aldınız?", "Kapan Anda mendapatkannya?", "Bila anda memperolehnya?", "什么时候获得的？", "¿Cuándo lo obtuviste?", "Quand l'avez-vous eu ?", "Quando você o obteve?", "Когда вы его получили?", "Wann haben Sie es bekommen?"]),
    next: T("Next", ["পরবর্তী", "आगे", "آگے", "التالي", "بعدی", "İleri", "Lanjut", "Seterusnya", "下一步", "Siguiente", "Suivant", "Próximo", "Далее", "Weiter"]),
    back: T("Back", ["পেছনে", "पीछे", "پیچھے", "رجوع", "بازگشت", "Geri", "Kembali", "Kembali", "返回", "Atrás", "Retour", "Voltar", "Назад", "Zurück"]),
    skip: T("Skip", ["বাদ দিন", "छोड़ें", "چھوڑیں", "تخطي", "رد شدن", "Atla", "Lewati", "Langkau", "跳过", "Omitir", "Passer", "Pular", "Пропустить", "Überspringen"]),
    save: T("Save to my vault", ["ভল্টে রাখুন", "खज़ाने में सहेजें", "خزانے میں محفوظ کریں", "احفظ في خزنتي", "ذخیره در گاوصندوق", "Kasama kaydet", "Simpan ke brankas", "Simpan ke peti", "保存到保险库", "Guardar en mi bóveda", "Enregistrer", "Salvar no cofre", "Сохранить", "Speichern"]),
    cancel: T("Cancel", ["বাতিল", "रद्द करें", "منسوخ", "إلغاء", "لغو", "İptal", "Batal", "Batal", "取消", "Cancelar", "Annuler", "Cancelar", "Отмена", "Abbrechen"]),
    t_necklace: T("Necklace", ["নেকলেস", "हार", "ہار", "قلادة", "گردنبند", "Kolye", "Kalung", "Rantai leher", "项链", "Collar", "Collier", "Colar", "Колье", "Halskette"]),
    t_ring: T("Ring", ["আংটি", "अंगूठी", "انگوٹھی", "خاتم", "انگشتر", "Yüzük", "Cincin", "Cincin", "戒指", "Anillo", "Bague", "Anel", "Кольцо", "Ring"]),
    t_bangle: T("Bangle", ["চুড়ি", "चूड़ी", "چوڑی", "إسوارة", "النگو", "Bilezik", "Gelang keroncong", "Gelang tangan", "手镯", "Brazalete", "Jonc", "Pulseira rígida", "Браслет-обруч", "Armreif"]),
    t_bracelet: T("Bracelet", ["ব্রেসলেট", "ब्रेसलेट", "بریسلیٹ", "سوار", "دستبند", "Bileklik", "Gelang", "Rantai tangan", "手链", "Pulsera", "Bracelet", "Pulseira", "Браслет", "Armband"]),
    t_chain: T("Chain", ["চেইন", "चेन", "چین", "سلسلة", "زنجیر", "Zincir", "Rantai", "Rantai", "链子", "Cadena", "Chaîne", "Corrente", "Цепочка", "Kette"]),
    t_earrings: T("Earrings", ["কানের দুল", "झुमके", "بالیاں", "أقراط", "گوشواره", "Küpe", "Anting", "Subang", "耳环", "Pendientes", "Boucles d'oreilles", "Brincos", "Серьги", "Ohrringe"]),
    t_pendant: T("Pendant", ["লকেট", "लॉकेट", "لاکٹ", "قلادة صغيرة", "آویز", "Kolye ucu", "Liontin", "Loket", "吊坠", "Colgante", "Pendentif", "Pingente", "Кулон", "Anhänger"]),
    t_coin: T("Coin", ["কয়েন", "सिक्का", "سکہ", "عملة", "سکه", "Sikke", "Koin", "Syiling", "Gold 币", "Moneda", "Pièce", "Moeda", "Монета", "Münze"]),
    t_bar: T("Bar", ["বার", "बिस्कुट", "بسکٹ", "سبيكة", "شمش", "Külçe", "Batangan", "Jongkong", "Gold 条", "Lingote", "Lingot", "Barra", "Слиток", "Barren"]),
    t_other: T("Other", ["অন্যান্য", "अन्य", "دیگر", "أخرى", "سایر", "Diğer", "Lainnya", "Lain-lain", "其他", "Otro", "Autre", "Outro", "Другое", "Sonstiges"]),
    u_vori: T("vori", ["ভরি"]), u_ana: T("ana", ["আনা"]), u_rati: T("rati", ["রতি"]), u_point: T("point", ["পয়েন্ট"]),
    u_tola: T("tola", ["তোলা", "तोला", "تولہ", "تولة"]), u_masha: T("masha", ["মাশা", "माशा", "ماشہ", "ماشة"]), u_ratti: T("ratti", ["রতি", "रत्ती", "رتی", "رتي"]),
    u_g: T("grams", ["গ্রাম", "ग्राम", "گرام", "غرام", "گرم", "gram", "gram", "gram", "克", "gramos", "grammes", "gramas", "грамм", "Gramm"]),
    u_ozt: T("troy oz", ["ট্রয় আউন্স", "ट्रॉय औंस", "ٹرائے اونس", "أونصة", "اونس", "ons", "ons troi", "auns troy", "金衡盎司", "oz troy", "once troy", "onça troy", "тр. унция", "Feinunze"]),
    sys: T("Weigh in", ["ওজনের একক", "वज़न की इकाई", "وزن کی اکائی", "وحدة الوزن", "واحد وزن", "Birim", "Satuan", "Unit", "单位", "Unidad", "Unité", "Unidade", "Единица", "Einheit"]),
    nostones: T("No stones", ["পাথর নেই", "पत्थर नहीं", "پتھر نہیں", "بدون أحجار", "بدون سنگ", "Taşsız", "Tanpa batu", "Tiada batu", "无宝石", "Sin piedras", "Sans pierres", "Sem pedras", "Без камней", "Ohne Steine"]),
    stones: T("Yes, it has stones", ["হ্যাঁ, পাথর আছে", "हाँ, पत्थर हैं", "ہاں، پتھر ہیں", "نعم، فيها أحجار", "بله، سنگ دارد", "Evet, taşlı", "Ya, ada batunya", "Ya, ada batu", "有宝石", "Sí, tiene piedras", "Oui, avec pierres", "Sim, tem pedras", "Да, с камнями", "Ja, mit Steinen"]),
    stone_w: T("Approximate stone weight, in the same unit", ["পাথরের আনুমানিক ওজন (একই এককে)", "पत्थरों का अनुमानित वज़न (उसी इकाई में)", "پتھروں کا اندازاً وزن (اسی اکائی میں)", "وزن الأحجار التقريبي (بنفس الوحدة)", "وزن تقریبی سنگ‌ها (با همان واحد)", "Yaklaşık taş ağırlığı (aynı birimle)", "Perkiraan berat batu (satuan sama)", "Anggaran berat batu (unit sama)", "宝石大约重量（同一单位）", "Peso aproximado de las piedras (misma unidad)", "Poids approximatif des pierres (même unité)", "Peso aproximado das pedras (mesma unidade)", "Примерный вес камней (в той же единице)", "Ungefähres Steingewicht (gleiche Einheit)"]),
    year: T("Year", ["সাল", "वर्ष", "سال", "السنة", "سال", "Yıl", "Tahun", "Tahun", "年份", "Año", "Année", "Ano", "Год", "Jahr"]),
    paid: T("Price paid, optional", ["কত দামে কিনেছিলেন (ঐচ্ছিক)", "कितने में खरीदा (वैकल्पिक)", "کتنے میں خریدا (اختیاری)", "السعر المدفوع (اختياري)", "قیمت خرید (اختیاری)", "Ödenen fiyat (isteğe bağlı)", "Harga beli (opsional)", "Harga dibayar (pilihan)", "购买价格（可选）", "Precio pagado (opcional)", "Prix payé (facultatif)", "Preço pago (opcional)", "Цена покупки (необязательно)", "Kaufpreis (optional)"]),
    name: T("Give it a name, optional", ["একটি নাম দিন (ঐচ্ছিক)", "नाम दें (वैकल्पिक)", "نام دیں (اختیاری)", "سمّها (اختياري)", "یک نام بگذارید (اختیاری)", "Bir ad verin (isteğe bağlı)", "Beri nama (opsional)", "Beri nama (pilihan)", "起个名字（可选）", "Ponle un nombre (opcional)", "Donnez-lui un nom (facultatif)", "Dê um nome (opcional)", "Назовите (необязательно)", "Name (optional)"]),
    v_shop: T("Shop price today", ["আজকের দোকানের দাম", "आज का दुकान भाव", "آج کی دکان کی قیمت", "سعر المحل اليوم", "قیمت امروز بازار", "Bugünkü kuyumcu fiyatı", "Harga toko hari ini", "Harga kedai hari ini", "今日店铺价", "Precio de tienda hoy", "Prix boutique aujourd'hui", "Preço de loja hoje", "Цена в магазине сегодня", "Ladenpreis heute"]),
    v_exch: T("If exchanged for new jewellery", ["নতুন গহনার সাথে বদল করলে", "नए गहनों से बदलने पर", "نئے زیور سے بدلنے پر", "عند الاستبدال بمجوهرات جديدة", "در صورت تعویض با جواهر نو", "Yenisiyle değiştirilirse", "Jika ditukar perhiasan baru", "Jika ditukar barang kemas baru", "换购新首饰时", "Si lo cambias por joyas nuevas", "En échange de bijoux neufs", "Se trocar por joias novas", "При обмене на новые изделия", "Bei Tausch gegen neuen Schmuck"]),
    v_cash: T("If sold to a shop", ["দোকানে বিক্রি করলে", "दुकान पर बेचने पर", "دکان پر بیچنے پر", "عند البيع لمحل", "در صورت فروش به مغازه", "Kuyumcuya satılırsa", "Jika dijual ke toko", "Jika dijual ke kedai", "卖给店铺时", "Si lo vendes a una tienda", "En cas de vente", "Se vender a uma loja", "При продаже магазину", "Bei Verkauf an Händler"]),
    v_intl: T("International spot value", ["আন্তর্জাতিক বাজারমূল্য", "अंतरराष्ट्रीय हाजिर मूल्य", "بین الاقوامی مارکیٹ قیمت", "القيمة بالسعر العالمي", "ارزش به قیمت جهانی", "Uluslararası spot değer", "Nilai spot internasional", "Nilai spot antarabangsa", "国际现货价值", "Valor spot internacional", "Valeur spot internationale", "Valor spot internacional", "По мировой цене", "Weltmarktwert"]),
    by_item: T("Value by piece", ["গহনা অনুযায়ী মূল্য", "गहनों के अनुसार कीमत", "زیور کے لحاظ سے قیمت", "القيمة حسب القطعة", "ارزش به تفکیک تکه", "Parçaya göre değer", "Nilai per keping", "Nilai mengikut barang", "按件价值", "Valor por pieza", "Valeur par pièce", "Valor por peça", "Стоимость по изделиям", "Wert je Stück"]),
    by_karat: T("Value by karat", ["ক্যারেট অনুযায়ী মূল্য", "कैरेट के अनुसार कीमत", "قیراط کے لحاظ سے قیمت", "القيمة حسب العيار", "ارزش به تفکیک عیار", "Ayara göre değer", "Nilai per karat", "Nilai mengikut karat", "按K值价值", "Valor por quilates", "Valeur par carat", "Valor por quilate", "Стоимость по пробе", "Wert nach Karat"]),
    history: T("Your gold over time", ["সময়ের সাথে আপনার Gold", "समय के साथ आपका Gold", "وقت کے ساتھ آپ کا Gold", "Gold الخاص بك عبر الزمن", "Gold شما در طول زمان", "Zaman içinde Gold'unuz", "Gold Anda dari waktu ke waktu", "Gold anda dari masa ke masa", "您的 Gold 走势", "Tu Gold en el tiempo", "Votre Gold dans le temps", "Seu Gold ao longo do tempo", "Ваш Gold во времени", "Ihr Gold im Zeitverlauf"]),
    hist_note: T("International value of your pure gold, in {cur}", ["আপনার খাঁটি Gold-এর আন্তর্জাতিক মূল্য, {cur}-এ", "आपके शुद्ध Gold का अंतरराष्ट्रीय मूल्य, {cur} में", "آپ کے خالص Gold کی بین الاقوامی قیمت، {cur} میں", "القيمة العالمية لـ Gold الخالص لديك بـ {cur}", "ارزش جهانی Gold خالص شما به {cur}", "Saf Gold'unuzun uluslararası değeri, {cur}", "Nilai internasional Gold murni Anda, dalam {cur}", "Nilai antarabangsa Gold tulen anda, dalam {cur}", "您纯 Gold 的国际价值（{cur}）", "Valor internacional de tu Gold puro, en {cur}", "Valeur internationale de votre Gold pur, en {cur}", "Valor internacional do seu Gold puro, em {cur}", "Мировая стоимость вашего чистого Gold, {cur}", "Weltmarktwert Ihres reinen Golds in {cur}"]),
    zakat: T("Zakat", ["যাকাত", "ज़कात", "زکوٰۃ", "الزكاة", "زکات", "Zekât", "Zakat", "Zakat", "天课", "Zakat", "Zakat", "Zakat", "Закят", "Zakat"]),
    zakat_due: T("Due this year: {v}", ["এ বছর প্রদেয়: {v}", "इस वर्ष देय: {v}", "اس سال واجب: {v}", "المستحق هذا العام: {v}", "قابل پرداخت امسال: {v}", "Bu yıl ödenecek: {v}", "Wajib tahun ini: {v}", "Perlu dibayar tahun ini: {v}", "今年应付：{v}", "A pagar este año: {v}", "Dû cette année : {v}", "Devido este ano: {v}", "К уплате в этом году: {v}", "Fällig dieses Jahr: {v}"]),
    zakat_no: T("Below the 85 g nisab: no zakat due on this gold alone", ["৮৫ গ্রাম নিসাবের নিচে: শুধু এই Gold-এর উপর যাকাত নেই", "85 ग्राम निसाब से कम: केवल इस Gold पर ज़कात नहीं", "85 گرام نصاب سے کم: صرف اس Gold پر زکوٰۃ نہیں", "أقل من نصاب 85 غرامًا: لا زكاة على هذا الـ Gold وحده", "کمتر از نصاب ۸۵ گرم: زکات تنها به این Gold تعلق نمی‌گیرد", "85 g nisabın altında: yalnız bu Gold için zekât yok", "Di bawah nisab 85 g: tidak wajib zakat untuk Gold ini saja", "Di bawah nisab 85 g: tiada zakat untuk Gold ini sahaja", "低于85克门槛：仅此 Gold 无需缴纳", "Por debajo del nisab de 85 g: sin zakat solo por este Gold", "Sous le nisab de 85 g : pas de zakat sur ce Gold seul", "Abaixo do nisab de 85 g: sem zakat só sobre este Gold", "Ниже нисаба 85 г: закят только с этого Gold не нужен", "Unter dem Nisab von 85 g: keine Zakat nur auf dieses Gold"]),
    zakat_note: T("Based on 85 g of pure gold and 2.5%. Confirm the ruling with a scholar you trust.", ["৮৫ গ্রাম খাঁটি Gold ও ২.৫% হারে হিসাব। বিধান সম্পর্কে নির্ভরযোগ্য আলেমের সাথে নিশ্চিত হোন।", "85 ग्राम शुद्ध Gold और 2.5% पर आधारित। हुक्म किसी भरोसेमंद आलिम से पुष्टि करें।", "85 گرام خالص Gold اور 2.5% کی بنیاد پر۔ حکم کسی معتبر عالم سے تصدیق کریں۔", "على أساس 85 غرامًا من Gold الخالص و2.5%. تحقق من الحكم مع عالم تثق به.", "بر پایه ۸۵ گرم Gold خالص و ۲٫۵٪. حکم را با عالمی مورد اعتماد بررسی کنید.", "85 g saf Gold ve %2,5 esas alınmıştır. Hükmü güvendiğiniz bir âlime danışın.", "Berdasarkan 85 g Gold murni dan 2,5%. Pastikan hukumnya dengan ulama tepercaya.", "Berdasarkan 85 g Gold tulen dan 2.5%. Sahkan hukumnya dengan ulama dipercayai.", "按85克纯 Gold 及2.5%计算。请向可信赖的学者确认。", "Basado en 85 g de Gold puro y 2,5%. Confirma el dictamen con un erudito de confianza.", "Sur la base de 85 g de Gold pur et 2,5 %. Confirmez auprès d'un savant de confiance.", "Com base em 85 g de Gold puro e 2,5%. Confirme com um estudioso de confiança.", "Исходя из 85 г чистого Gold и 2,5%. Уточните у доверенного богослова.", "Basierend auf 85 g reinem Gold und 2,5 %. Bitte mit einem Gelehrten Ihres Vertrauens prüfen."]),
    gain: T("since you got it", ["কেনার পর থেকে", "खरीदने के बाद से", "خریدنے کے بعد سے", "منذ حصولك عليها", "از زمان خرید", "aldığınızdan beri", "sejak Anda memilikinya", "sejak anda memilikinya", "自获得以来", "desde que lo obtuviste", "depuis l'achat", "desde que você comprou", "с момента покупки", "seit dem Kauf"]),
    of_total: T("of total", ["মোটের", "कुल का", "کل کا", "من الإجمالي", "از کل", "toplamın", "dari total", "daripada jumlah", "占总额", "del total", "du total", "do total", "от общей суммы", "vom Gesamtwert"]),
    del: T("Remove", ["মুছুন", "हटाएँ", "ہٹائیں", "إزالة", "حذف", "Kaldır", "Hapus", "Buang", "删除", "Quitar", "Retirer", "Remover", "Удалить", "Entfernen"]),
    empty_t: T("Your vault is empty", ["আপনার ভল্ট খালি", "आपका खज़ाना खाली है", "آپ کا خزانہ خالی ہے", "خزنتك فارغة", "گاوصندوق شما خالی است", "Kasanız boş", "Brankas Anda kosong", "Peti anda kosong", "您的保险库是空的", "Tu bóveda está vacía", "Votre coffre est vide", "Seu cofre está vazio", "Ваш сейф пуст", "Ihr Tresor ist leer"]),
    empty_b: T("Add your first piece. It takes five quick questions.", ["প্রথম গহনাটি যোগ করুন। মাত্র পাঁচটি সহজ প্রশ্ন।", "पहला गहना जोड़ें। बस पाँच आसान सवाल।", "پہلا زیور شامل کریں۔ صرف پانچ آسان سوال۔", "أضف قطعتك الأولى. خمسة أسئلة سريعة فقط.", "اولین تکه را اضافه کنید. فقط پنج پرسش کوتاه.", "İlk parçanızı ekleyin. Sadece beş kısa soru.", "Tambahkan yang pertama. Hanya lima pertanyaan singkat.", "Tambah barang pertama. Hanya lima soalan ringkas.", "添加第一件。只需五个简单问题。", "Añade la primera pieza. Son cinco preguntas rápidas.", "Ajoutez la première pièce. Cinq questions rapides.", "Adicione a primeira peça. São cinco perguntas rápidas.", "Добавьте первое изделие. Всего пять вопросов.", "Fügen Sie das erste Stück hinzu. Fünf kurze Fragen."]),
    save_t: T("Keep your vault safe", ["আপনার ভল্ট সংরক্ষণ করুন", "अपना खज़ाना सुरक्षित रखें", "اپنا خزانہ محفوظ رکھیں", "احفظ خزنتك", "گاوصندوق خود را ذخیره کنید", "Kasanızı güvenceye alın", "Simpan brankas Anda", "Simpan peti anda", "保存您的保险库", "Guarda tu bóveda", "Sauvegardez votre coffre", "Guarde seu cofre", "Сохраните сейф", "Tresor sichern"]),
    save_b: T("Sign in with your email to save your gold and see it on any device. No password needed.", ["ইমেইল দিয়ে সাইন ইন করুন, যেকোনো ডিভাইসে আপনার Gold-এর হিসাব দেখুন। পাসওয়ার্ড লাগবে না।", "ईमेल से साइन इन करें और किसी भी डिवाइस पर अपना Gold देखें। पासवर्ड की ज़रूरत नहीं।", "ای میل سے سائن ان کریں اور کسی بھی ڈیوائس پر اپنا Gold دیکھیں۔ پاس ورڈ کی ضرورت نہیں۔", "سجّل الدخول ببريدك لحفظ Gold الخاص بك ورؤيته على أي جهاز. دون كلمة مرور.", "با ایمیل وارد شوید تا Gold شما ذخیره و در هر دستگاهی دیده شود. بدون رمز.", "Gold'unuzu kaydetmek ve her cihazda görmek için e-postayla girin. Şifre gerekmez.", "Masuk dengan email untuk menyimpan Gold Anda di semua perangkat. Tanpa kata sandi.", "Log masuk dengan e-mel untuk menyimpan Gold anda di semua peranti. Tanpa kata laluan.", "用邮箱登录即可保存您的 Gold 并在任何设备查看。无需密码。", "Entra con tu correo para guardar tu Gold y verlo en cualquier dispositivo. Sin contraseña.", "Connectez-vous par e-mail pour retrouver votre Gold sur tous vos appareils. Sans mot de passe.", "Entre com seu e-mail para salvar e ver seu Gold em qualquer aparelho. Sem senha.", "Войдите по e-mail, чтобы сохранить ваш Gold и видеть его на любом устройстве. Без пароля.", "Mit E-Mail anmelden und Ihr Gold auf jedem Gerät sehen. Ohne Passwort."]),
    next_t: T("What next", ["এরপর কী", "आगे क्या", "اب کیا کریں", "الخطوة التالية", "قدم بعدی", "Sırada ne var", "Langkah berikutnya", "Langkah seterusnya", "下一步", "Qué sigue", "Et ensuite", "Próximos passos", "Что дальше", "Wie geht es weiter"]),
    next_alert: T("Get an email when 24K gold reaches your price", ["24K Gold আপনার দামে পৌঁছালে ইমেইল পান", "जब 24K Gold आपके भाव पर पहुँचे, ईमेल पाएँ", "جب 24K Gold آپ کی قیمت تک پہنچے تو ای میل پائیں", "احصل على بريد إلكتروني عندما يصل Gold عيار 24K إلى سعرك", "وقتی Gold 24K به قیمت دلخواه شما رسید، ایمیل بگیرید", "24K Gold fiyatınıza ulaştığında e-posta alın", "Dapatkan email saat Gold 24K mencapai harga Anda", "Terima e-mel apabila Gold 24K mencapai harga anda", "24K Gold 达到您的目标价时收到邮件", "Recibe un correo cuando el Gold de 24K llegue a tu precio", "Recevez un e-mail quand le Gold 24K atteint votre prix", "Receba um e-mail quando o Gold 24K atingir seu preço", "Получите письмо, когда Gold 24K достигнет вашей цены", "Erhalten Sie eine E-Mail, wenn 24K Gold Ihren Preis erreicht"]),
    next_signal: T("See what is moving the gold market", ["Gold বাজারে কী প্রভাব ফেলছে দেখুন", "देखें Gold बाज़ार को क्या चला रहा है", "دیکھیں Gold مارکیٹ کو کیا چلا رہا ہے", "اطلع على ما يحرك سوق Gold", "ببینید چه چیزی بازار Gold را حرکت می‌دهد", "Gold piyasasını neyin hareket ettirdiğini görün", "Lihat apa yang menggerakkan pasar Gold", "Lihat apa yang menggerakkan pasaran Gold", "了解是什么在推动 Gold 市场", "Mira qué mueve el mercado del Gold", "Voyez ce qui fait bouger le marché du Gold", "Veja o que move o mercado de Gold", "Узнайте, что движет рынком Gold", "Sehen Sie, was den Gold-Markt bewegt"]),
    email: T("Email address", ["ইমেইল ঠিকানা", "ईमेल पता", "ای میل پتہ", "البريد الإلكتروني", "نشانی ایمیل", "E-posta adresi", "Alamat email", "Alamat e-mel", "电子邮箱", "Correo electrónico", "Adresse e-mail", "E-mail", "Электронная почта", "E-Mail-Adresse"]),
    send: T("Send sign-in link", ["সাইন-ইন লিংক পাঠান", "साइन-इन लिंक भेजें", "سائن ان لنک بھیجیں", "أرسل رابط الدخول", "ارسال پیوند ورود", "Giriş bağlantısı gönder", "Kirim tautan masuk", "Hantar pautan log masuk", "发送登录链接", "Enviar enlace", "Envoyer le lien", "Enviar link", "Отправить ссылку", "Anmeldelink senden"]),
    sent: T("Check your email and tap the sign-in link.", ["ইমেইল দেখুন এবং সাইন-ইন লিংকে চাপুন।", "अपना ईमेल देखें और साइन-इन लिंक पर टैप करें।", "اپنی ای میل دیکھیں اور سائن ان لنک پر ٹیپ کریں۔", "افتح بريدك واضغط رابط الدخول.", "ایمیل خود را ببینید و روی پیوند ورود بزنید.", "E-postanızı açıp giriş bağlantısına dokunun.", "Buka email Anda dan ketuk tautan masuk.", "Semak e-mel dan tekan pautan log masuk.", "请查收邮件并点击登录链接。", "Revisa tu correo y toca el enlace.", "Consultez vos e-mails et touchez le lien.", "Confira seu e-mail e toque no link.", "Проверьте почту и нажмите ссылку.", "Prüfen Sie Ihre E-Mails und tippen Sie auf den Link."]),
    signed: T("Saved to your account", ["আপনার অ্যাকাউন্টে সংরক্ষিত", "आपके खाते में सहेजा गया", "آپ کے اکاؤنٹ میں محفوظ", "محفوظ في حسابك", "در حساب شما ذخیره شد", "Hesabınıza kaydedildi", "Tersimpan di akun Anda", "Disimpan dalam akaun anda", "已保存到您的账户", "Guardado en tu cuenta", "Enregistré dans votre compte", "Salvo na sua conta", "Сохранено в аккаунте", "Im Konto gespeichert"]),
    signout: T("Sign out", ["সাইন আউট", "साइन आउट", "سائن آؤٹ", "تسجيل الخروج", "خروج", "Çıkış", "Keluar", "Log keluar", "退出", "Cerrar sesión", "Se déconnecter", "Sair", "Выйти", "Abmelden"]),
    src_local: T("Shop prices: {src}, per gram, set {d}. Exchange and sale values use {src} deductions of {x}% and {s}%.", ["দোকানের দাম: {src}, প্রতি গ্রাম, নির্ধারিত {d}। বদল ও বিক্রির মূল্যে {src}-এর {x}% ও {s}% কর্তন ধরা হয়েছে।", "दुकान भाव: {src}, प्रति ग्राम, {d} को तय। बदलने और बेचने की कीमत में {src} की {x}% और {s}% कटौती ली गई है।"]),
    src_local_ex: T("Shop prices: {src}, per gram, set {d}. Exchange and sale values use example deductions of {x}% and {s}%. These are our assumptions, not figures published by {src}; ask your shop for its own.", ["", "दुकान भाव: {src}, प्रति ग्राम, {d} को तय। बदलने और बेचने की कीमत में उदाहरण के तौर पर {x}% और {s}% कटौती ली गई है। ये हमारे अनुमान हैं, {src} के जारी किए आंकड़े नहीं; अपने ज्वैलर से उसकी कटौती पूछें।"]),
    src_intl: T("International price: {src}, {d}.", ["আন্তর্জাতিক দাম: {src}, {d}।", "अंतरराष्ट्रीय भाव: {src}, {d}।", "بین الاقوامی قیمت: {src}، {d}۔", "السعر العالمي: {src}، {d}.", "قیمت جهانی: {src}، {d}.", "Uluslararası fiyat: {src}, {d}.", "Harga internasional: {src}, {d}.", "Harga antarabangsa: {src}, {d}.", "国际价格：{src}，{d}。", "Precio internacional: {src}, {d}.", "Prix international : {src}, {d}.", "Preço internacional: {src}, {d}.", "Мировая цена: {src}, {d}.", "Weltmarktpreis: {src}, {d}."]),
    no_local: T("No local jewellers' rate is connected for your country yet, so values use the international price. Shops usually charge more and pay less.", ["আপনার দেশের স্থানীয় দর এখনও যুক্ত হয়নি, তাই আন্তর্জাতিক দাম ব্যবহার করা হয়েছে।", "आपके देश का स्थानीय भाव अभी जुड़ा नहीं है, इसलिए अंतरराष्ट्रीय भाव इस्तेमाल हुआ है। दुकानें आमतौर पर ज़्यादा लेती हैं और कम देती हैं।", "آپ کے ملک کا مقامی نرخ ابھی منسلک نہیں، اس لیے بین الاقوامی قیمت استعمال ہوئی ہے۔ دکانیں عموماً زیادہ لیتی اور کم دیتی ہیں۔", "لم يُربط سعر محلي لبلدك بعد، لذا نستخدم السعر العالمي. تبيع المحلات عادة بأعلى وتشتري بأقل.", "نرخ محلی کشور شما هنوز متصل نشده و قیمت جهانی استفاده شده است.", "Ülkeniz için yerel kuyumcu fiyatı henüz bağlı değil; değerler uluslararası fiyatla hesaplanır.", "Harga lokal negara Anda belum terhubung, jadi nilai memakai harga internasional.", "Harga tempatan negara anda belum disambung, jadi nilai menggunakan harga antarabangsa.", "尚未接入您所在国家的本地价格，因此使用国际价格。", "Aún no hay precio local para tu país, así que usamos el precio internacional. Las tiendas suelen cobrar más y pagar menos.", "Pas encore de prix local pour votre pays : valeurs au prix international.", "Ainda não há preço local para seu país; usamos o preço internacional.", "Местные цены для вашей страны пока не подключены, используется мировая цена.", "Für Ihr Land ist noch kein Ladenpreis verbunden; Werte nach Weltmarktpreis."]),
    example: T("Example vault. Your own gold is never mixed with it.", ["এটি একটি উদাহরণ। আপনার নিজের Gold-এর সাথে এটি মেশানো হয় না।", "यह एक उदाहरण है। आपका अपना Gold इसमें नहीं मिलाया जाता।", "یہ ایک مثال ہے۔ آپ کا اپنا Gold اس میں شامل نہیں ہوتا۔", "هذه خزنة تجريبية ولا تختلط بـ Gold الخاص بك.", "این یک نمونه است و با Gold شما ترکیب نمی‌شود.", "Örnek kasa. Kendi Gold'unuzla karışmaz.", "Brankas contoh. Tidak tercampur dengan Gold Anda.", "Peti contoh. Tidak bercampur dengan Gold anda.", "示例保险库，不会与您的 Gold 混合。", "Bóveda de ejemplo. No se mezcla con tu Gold.", "Coffre d'exemple, séparé de votre Gold.", "Cofre de exemplo. Não se mistura com seu Gold.", "Пример сейфа. Не смешивается с вашим Gold.", "Beispieltresor. Wird nicht mit Ihrem Gold vermischt."]),
    clear_ex: T("Start my own vault", ["নিজের ভল্ট শুরু করুন", "अपना खज़ाना शुरू करें", "اپنا خزانہ شروع کریں", "ابدأ خزنتي", "شروع گاوصندوق خودم", "Kendi kasamı başlat", "Mulai brankas saya", "Mula peti saya", "开始我的保险库", "Empezar mi bóveda", "Créer mon coffre", "Começar meu cofre", "Создать свой сейф", "Eigenen Tresor starten"]),
    weight_total: T("Total weight", ["মোট ওজন", "कुल वज़न", "کل وزن", "الوزن الإجمالي", "وزن کل", "Toplam ağırlık", "Berat total", "Jumlah berat", "总重量", "Peso total", "Poids total", "Peso total", "Общий вес", "Gesamtgewicht"]),
    today: T("today", ["আজ", "आज", "آج", "اليوم", "امروز", "bugün", "hari ini", "hari ini", "今日", "hoy", "aujourd'hui", "hoje", "сегодня", "heute"]),
    trad: T("Traditional", ["সনাতন", "पारंपरिक", "روایتی", "تقليدي", "سنتی", "Geleneksel", "Tradisional", "Tradisional", "传统", "Tradicional", "Traditionnel", "Tradicional", "Традиционное", "Traditionell"]),
    step: T("Question {n} of 5", ["প্রশ্ন {n} / ৫", "प्रश्न {n} / 5", "سوال {n} / 5", "السؤال {n} من 5", "پرسش {n} از ۵", "Soru {n} / 5", "Pertanyaan {n} dari 5", "Soalan {n} daripada 5", "第 {n} 题，共 5 题", "Pregunta {n} de 5", "Question {n} sur 5", "Pergunta {n} de 5", "Вопрос {n} из 5", "Frage {n} von 5"]),
    stones_lbl: T("stones", ["পাথর", "पत्थर", "پتھر", "أحجار", "سنگ", "taş", "batu", "batu", "宝石", "piedras", "pierres", "pedras", "камни", "Steine"]),
    per_g: T("Today's price per gram", ["আজকের প্রতি গ্রামের দাম", "आज प्रति ग्राम भाव", "آج فی گرام قیمت", "سعر الغرام اليوم", "قیمت هر گرم امروز", "Bugün gram fiyatı", "Harga per gram hari ini", "Harga segram hari ini", "今日每克价格", "Precio por gramo hoy", "Prix du gramme aujourd'hui", "Preço por grama hoje", "Цена за грамм сегодня", "Grammpreis heute"]),
    est24: T("24K shop price estimated from the 22K rate.", ["২৪ ক্যারেটের দাম ২২ ক্যারেটের দর থেকে আনুমানিক।", "24 कैरेट का दुकान भाव 22 कैरेट के रेट से अनुमानित है।"])
  };
  GT.addDict(V);
  var t = GT.t;

  /* ---------------- units and countries ---------------- */
  var SYS = {
    bd: [["vori", 11.664], ["ana", 0.729], ["rati", 0.1215], ["point", 0.01215]],
    tola: [["tola", 11.6638], ["masha", 0.97198], ["ratti", 0.1215]],
    g: [["g", 1]],
    ozt: [["ozt", C.OZT]]
  };
  function defaultSys(c) { return c === "BD" ? "bd" : (c === "PK" || c === "IN" || c === "NP") ? "tola" : (c === "US" ? "g" : "g"); }
  function karatsFor(c) { return c === "BD" ? ["24", "22", "21", "18", "trad"] : ["24", "22", "21", "18", "14", "10", "9"]; }
  var TYPES = ["necklace", "ring", "bangle", "bracelet", "chain", "earrings", "pendant", "coin", "bar", "other"];
  var LOCALE = { en: "en-US", bn: "bn-BD", hi: "hi-IN", ur: "ur-PK", ar: "ar-AE", fa: "fa-IR", tr: "tr-TR", id: "id-ID", ms: "ms-MY", zh: "zh-CN", es: "es-ES", fr: "fr-FR", pt: "pt-BR", ru: "ru-RU", de: "de-DE" };
  var DEDUCT = { BD: { exch: 9, cash: 15, src: "BAJUS" } };

  function country() { return GT.getCountry() || GT.detectCountry(); }
  function currency() { return GT.C2C[country()] || "USD"; }
  function loc() { return LOCALE[GT.lang] || "en-US"; }
  function money(v, cur, dp) {
    cur = cur || currency();
    var o = { style: "currency", currency: cur, currencyDisplay: "narrowSymbol" };
    if (dp !== undefined) { o.minimumFractionDigits = dp; o.maximumFractionDigits = dp; } else if (Math.abs(v) >= 1000) { o.maximumFractionDigits = 0; }
    try { return new Intl.NumberFormat(loc(), o).format(v || 0); } catch (e) { return cur + " " + Math.round(v || 0); }
  }
  function num(v, dp) { try { return new Intl.NumberFormat(loc(), { maximumFractionDigits: dp === undefined ? 2 : dp }).format(v || 0); } catch (e) { return String(v); } }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function karatLabel(k) { return k === "trad" ? t("trad") : num(+k, 0) + "K"; }
  function fmtWeight(g, sys) {
    var u = SYS[sys || defaultSys(country())], rem = g, parts = [];
    if (u.length === 1) return num(g / u[0][1], u[0][0] === "ozt" ? 3 : 2) + " " + t("u_" + u[0][0]);
    u.forEach(function (x, i) {
      var q = i === u.length - 1 ? Math.round(rem / x[1] * 10) / 10 : Math.floor(rem / x[1] + 1e-9);
      rem -= q * x[1];
      if (q > 0) parts.push(num(q, i === u.length - 1 ? 1 : 0) + " " + t("u_" + x[0]));
    });
    return parts.join(" ") || "0";
  }

  /* ---------------- storage ---------------- */
  var KEY = "gt-vault-v1";
  function loadLocal() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } }
  function saveLocal(items) { try { localStorage.setItem(KEY, JSON.stringify(items)); } catch (e) {} }
  var items = loadLocal(), example = false;
  function uid() { return "l" + Date.now().toString(36) + Math.random().toString(36).slice(2, 7); }

  /* ---------------- Supabase (REST, no library) ---------------- */
  var session = null;
  try { session = JSON.parse(localStorage.getItem("gt-sb")); } catch (e) {}
  function sbHeaders(auth) {
    var h = { apikey: SB_KEY, "Content-Type": "application/json" };
    if (auth && session) h.Authorization = "Bearer " + session.access_token;
    return h;
  }
  function sb(path, opt, auth) {
    opt = opt || {}; opt.headers = Object.assign(sbHeaders(auth), opt.headers || {});
    return fetch(SB_URL + path, opt).then(function (r) {
      if (r.status === 401 && auth && session && !opt._retried) return refresh().then(function () { opt._retried = true; return sb(path, opt, auth); });
      if (!r.ok) return r.text().then(function (x) { throw new Error(r.status + " " + x); });
      return r.status === 204 ? null : r.json();
    });
  }
  function saveSession(s) { session = s; try { if (s) localStorage.setItem("gt-sb", JSON.stringify(s)); else localStorage.removeItem("gt-sb"); } catch (e) {} }
  function refresh() {
    if (!session || !session.refresh_token) return Promise.reject(new Error("no session"));
    return fetch(SB_URL + "/auth/v1/token?grant_type=refresh_token", { method: "POST", headers: sbHeaders(false), body: JSON.stringify({ refresh_token: session.refresh_token }) })
      .then(function (r) { if (!r.ok) throw new Error("refresh"); return r.json(); })
      .then(function (s) { saveSession({ access_token: s.access_token, refresh_token: s.refresh_token, email: (s.user && s.user.email) || session.email }); })
      .catch(function (e) { saveSession(null); paintAccount(); throw e; });
  }
  function readHashSession() {
    if (!/access_token=/.test(location.hash)) return;
    var p = new URLSearchParams(location.hash.slice(1));
    saveSession({ access_token: p.get("access_token"), refresh_token: p.get("refresh_token"), email: "" });
    history.replaceState(null, "", location.pathname + location.search);
    sb("/auth/v1/user", {}, true).then(function (u) { session.email = u.email; saveSession(session); paintAccount(); }).catch(function () {});
  }
  function toRow(it) {
    return { item_type: it.type, label: it.label || null, weight_g: +it.grams.toFixed(4), stone_g: +(it.stone || 0).toFixed(4), karat: it.karat,
      entered: it.entered || {}, bought_on: it.year ? it.year + "-01-01" : null, bought_price: it.paid || null, bought_currency: it.paid ? currency() : null };
  }
  function fromRow(r) {
    return { id: r.id, type: r.item_type, label: r.label || "", grams: +r.weight_g, stone: +r.stone_g, karat: r.karat, entered: r.entered || {},
      year: r.bought_on ? +r.bought_on.slice(0, 4) : null, paid: r.bought_price ? +r.bought_price : null };
  }
  function syncFromServer() {
    if (!session) return Promise.resolve();
    var pending = items.filter(function (i) { return String(i.id).charAt(0) === "l"; });
    var up = pending.length ? sb("/rest/v1/holdings", { method: "POST", headers: { Prefer: "return=minimal" }, body: JSON.stringify(pending.map(toRow)) }, true) : Promise.resolve();
    return up.then(function () {
      sb("/rest/v1/profiles", { method: "POST", headers: { Prefer: "resolution=merge-duplicates,return=minimal" },
        body: JSON.stringify({ id: jwtSub(), country: country(), language: GT.lang || "en", currency: currency() }) }, true).catch(function () {});
      return sb("/rest/v1/holdings?select=*&order=created_at.asc", {}, true);
    }).then(function (rows) { if (rows) { items = rows.map(fromRow); saveLocal(items); render(); } });
  }
  function jwtSub() { try { return JSON.parse(atob(session.access_token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))).sub; } catch (e) { return null; } }

  /* ---------------- prices ---------------- */
  var SNAP = null, LOCAL = {}, LOCAL_AT = null, LOCAL_DAY = null, LOCAL_SRC = "", HIST = null;
  function fxFor(cur) {
    if (!SNAP) return 1;
    if (SNAP.rates && SNAP.rates[cur]) return +SNAP.rates[cur];
    if (SNAP.fx[cur]) return SNAP.fx[cur];
    return null;
  }
  function loadLocalRates() {
    var c = country(), db = {}, dbAt = null, dbSrc = "";
    LOCAL = {}; LOCAL_AT = null; LOCAL_DAY = null; LOCAL_SRC = "";
    var fromDb = sb("/rest/v1/local_rates?select=karat,price_per_gram,currency,source,fetched_at&metal=eq.gold&country=eq." + encodeURIComponent(c), {}, false)
      .then(function (rows) {
        (rows || []).forEach(function (r) { if (r.currency === currency()) { db[r.karat] = +r.price_per_gram; dbAt = new Date(r.fetched_at); dbSrc = r.source; } });
      }).catch(function () {});
    var fromFile = fetch("/data/local-rates.json", { cache: "no-cache" }).then(function (x) { return x.json(); }).catch(function () { return {}; });
    return Promise.all([fromDb, fromFile]).then(function (r) {
      var f = r[1] && r[1][c], fAt = f && f.updated ? new Date(f.updated) : null;
      if (f && f.currency === currency() && f.gold && (!dbAt || (fAt && fAt > dbAt))) {
        Object.keys(f.gold).forEach(function (k) { LOCAL[k] = +f.gold[k]; }); LOCAL_AT = fAt; LOCAL_SRC = f.body;
        var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(f.announced || "");
        LOCAL_DAY = m ? new Date(+m[1], +m[2] - 1, +m[3]) : null;
        if (f.deductions) DEDUCT[c] = { exch: f.deductions.exchange_pct, cash: f.deductions.cash_pct, src: (DEDUCT[c] && DEDUCT[c].src) || "" };
      } else { LOCAL = db; LOCAL_AT = dbAt; LOCAL_SRC = dbSrc; }
    });
  }

  function valueOf(it) {
    var cur = currency(), fx = fxFor(cur);
    var useCur = fx ? cur : "USD"; if (!fx) fx = 1;
    var net = Math.max(0, it.grams - (it.stone || 0));
    var spotG = SNAP ? SNAP.usdPerOz / C.OZT * fx : 0;
    var p = it.karat === "trad" ? (LOCAL.trad && LOCAL["22"] ? LOCAL.trad / LOCAL["22"] * 0.9167 : 0.6) : GT.purity(+it.karat);
    var intl = net * p * spotG;
    var shopRate = LOCAL[it.karat] || (it.karat === "24" && LOCAL["22"] ? LOCAL["22"] / 0.9167 : null);
    var r = { net: net, pure: net * p, intl: intl, cur: useCur, shop: null, exch: null, cash: null };
    if (shopRate) {
      var d = DEDUCT[country()] || { exch: 10, cash: 15 };
      r.shop = net * shopRate; r.exch = r.shop * (1 - d.exch / 100); r.cash = r.shop * (1 - d.cash / 100);
    }
    r.head = r.shop != null ? r.shop : r.intl;
    r.gain = it.paid ? r.head - it.paid : null;
    return r;
  }

  /* ---------------- illustrations ---------------- */
  var G = '<defs><linearGradient id="vg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7E3A6"/><stop offset=".5" stop-color="#D4AE57"/><stop offset="1" stop-color="#8E6A22"/></linearGradient></defs>';
  var ART = {
    necklace: '<path d="M14 14c4 26 14 38 26 38s22-12 26-38" fill="none" stroke="url(#vg)" stroke-width="4" stroke-dasharray="1 5.5" stroke-linecap="round"/><circle cx="40" cy="56" r="9" fill="url(#vg)"/><circle cx="40" cy="56" r="4" fill="#0F0E0C" opacity=".35"/>',
    ring: '<ellipse cx="40" cy="46" rx="21" ry="19" fill="none" stroke="url(#vg)" stroke-width="7"/><path d="M31 22l9-11 9 11-9 8z" fill="#EFE8D8" stroke="#C9A24B" stroke-width="2"/>',
    bangle: '<ellipse cx="40" cy="42" rx="27" ry="23" fill="none" stroke="url(#vg)" stroke-width="9"/><ellipse cx="40" cy="42" rx="27" ry="23" fill="none" stroke="#FFF3CE" stroke-width="1.4" opacity=".7"/>',
    bracelet: '<path d="M12 44c0-14 13-24 28-24s28 10 28 24" fill="none" stroke="url(#vg)" stroke-width="6" stroke-dasharray="7 3"/><path d="M12 44c0 9 13 16 28 16s28-7 28-16" fill="none" stroke="url(#vg)" stroke-width="6" stroke-dasharray="7 3"/>',
    chain: '<g fill="none" stroke="url(#vg)" stroke-width="4.5"><ellipse cx="16" cy="44" rx="9" ry="6"/><ellipse cx="30" cy="40" rx="9" ry="6"/><ellipse cx="44" cy="36" rx="9" ry="6"/><ellipse cx="58" cy="32" rx="9" ry="6"/></g>',
    earrings: '<g><circle cx="26" cy="16" r="3.5" fill="url(#vg)"/><path d="M26 20v8" stroke="#C9A24B" stroke-width="2.5"/><path d="M26 28l-9 18h18z" fill="url(#vg)"/><circle cx="54" cy="16" r="3.5" fill="url(#vg)"/><path d="M54 20v8" stroke="#C9A24B" stroke-width="2.5"/><path d="M54 28l-9 18h18z" fill="url(#vg)"/></g>',
    pendant: '<path d="M40 8v14" stroke="#C9A24B" stroke-width="3"/><circle cx="40" cy="24" r="4" fill="none" stroke="url(#vg)" stroke-width="3"/><path d="M40 30l16 14-16 22-16-22z" fill="url(#vg)"/>',
    coin: '<circle cx="40" cy="44" r="25" fill="#7E5F1F"/><circle cx="40" cy="40" r="25" fill="url(#vg)"/><circle cx="40" cy="40" r="19" fill="none" stroke="#FFF3CE" stroke-width="1.6" opacity=".8"/><text x="40" y="47" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="18" fill="#6B4E14">GT</text>',
    bar: '<polygon points="12,56 68,56 62,36 18,36" fill="url(#vg)"/><polygon points="18,36 62,36 66,30 22,30" fill="#F7E3A6"/><text x="40" y="51" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="10" fill="#6B4E14">999.9</text>',
    other: '<path d="M40 12l8 18 19 2-14 13 4 19-17-10-17 10 4-19-14-13 19-2z" fill="url(#vg)"/>'
  };
  function art(type) { return '<svg viewBox="0 0 80 72" aria-hidden="true">' + G + (ART[type] || ART.other) + "</svg>"; }

  /* ---------------- wizard ---------------- */
  var draft = null, step = 1;
  var wiz = $("#v-wizard");
  function openWizard() {
    if (example) { items = loadLocal(); example = false; }
    draft = { type: null, sys: defaultSys(country()), w: {}, karat: null, stones: false, sw: {}, year: null, paid: null, label: "" };
    step = 1; paintWizard(); wiz.hidden = false; document.body.classList.add("v-modal-open");
    setTimeout(function () { var f = $(".vw-body button, .vw-body input", wiz); if (f) f.focus(); }, 40);
  }
  function closeWizard() { wiz.hidden = true; document.body.classList.remove("v-modal-open"); }
  function gramsOf(w, sys) { return SYS[sys].reduce(function (s, u) { return s + (parseFloat(w[u[0]]) || 0) * u[1]; }, 0); }
  function unitInputs(prefix, w) {
    return SYS[draft.sys].map(function (u) {
      return '<label class="vw-unit"><input type="number" inputmode="decimal" min="0" step="any" data-u="' + u[0] + '" data-p="' + prefix + '" value="' + (w[u[0]] || "") + '" placeholder="0"><span>' + esc(t("u_" + u[0])) + "</span></label>";
    }).join("");
  }
  function paintWizard() {
    var b = $(".vw-body", wiz), q = "", canNext = true;
    $(".vw-step", wiz).textContent = t("step", { n: num(step, 0) });
    $(".vw-bar i", wiz).style.width = (step * 20) + "%";
    if (step === 1) {
      q = '<h2>' + esc(t("q1")) + '</h2><div class="vw-tiles">' + TYPES.map(function (ty) {
        return '<button type="button" class="vw-tile' + (draft.type === ty ? " on" : "") + '" data-type="' + ty + '">' + art(ty) + "<span>" + esc(t("t_" + ty)) + "</span></button>";
      }).join("") + "</div>";
      canNext = !!draft.type;
    } else if (step === 2) {
      var sysOpts = ["bd", "tola", "g", "ozt"].map(function (s) {
        var nm = s === "bd" ? t("u_vori") + " · " + t("u_ana") + " · " + t("u_rati") : s === "tola" ? t("u_tola") + " · " + t("u_masha") : t("u_" + s);
        return '<option value="' + s + '"' + (draft.sys === s ? " selected" : "") + ">" + esc(nm) + "</option>";
      }).join("");
      q = '<h2>' + esc(t("q2")) + '</h2><div class="vw-units">' + unitInputs("w", draft.w) + '</div><p class="vw-eq" data-eq></p>' +
        '<label class="vw-sys"><span>' + esc(t("sys")) + '</span><select data-sys>' + sysOpts + "</select></label>";
      canNext = gramsOf(draft.w, draft.sys) > 0;
    } else if (step === 3) {
      q = '<h2>' + esc(t("q3")) + '</h2><div class="vw-karats">' + karatsFor(country()).map(function (k) {
        var p = k === "trad" ? "" : '<small>' + (GT.KARATS.filter(function (x) { return x.k === +k; })[0] || {}).mark + "</small>";
        return '<button type="button" class="vw-k' + (draft.karat === k ? " on" : "") + '" data-k="' + k + '"><b>' + esc(karatLabel(k)) + "</b>" + p + "</button>";
      }).join("") + "</div>";
      canNext = !!draft.karat;
    } else if (step === 4) {
      q = '<h2>' + esc(t("q4")) + '</h2><div class="vw-yn"><button type="button" class="vw-k' + (!draft.stones ? " on" : "") + '" data-st="0"><b>' + esc(t("nostones")) + '</b></button><button type="button" class="vw-k' + (draft.stones ? " on" : "") + '" data-st="1"><b>' + esc(t("stones")) + "</b></button></div>" +
        (draft.stones ? '<p class="vw-hint">' + esc(t("stone_w")) + '</p><div class="vw-units">' + unitInputs("s", draft.sw) + "</div>" : "");
    } else {
      var yr = new Date().getFullYear(), years = '<option value="">' + "</option>";
      for (var y = yr; y >= yr - 60; y--) years += '<option value="' + y + '"' + (draft.year === y ? " selected" : "") + ">" + num(y, 0).replace(/[,.\s٬،]/g, "") + "</option>";
      q = '<h2>' + esc(t("q5")) + '</h2><div class="vw-two"><label class="vw-f"><span>' + esc(t("year")) + '</span><select data-year>' + years + '</select></label>' +
        '<label class="vw-f"><span>' + esc(t("paid")) + ' (' + currency() + ')</span><input type="number" inputmode="decimal" min="0" step="any" data-paid value="' + (draft.paid || "") + '"></label></div>' +
        '<label class="vw-f"><span>' + esc(t("name")) + '</span><input type="text" maxlength="80" data-label value="' + esc(draft.label) + '"></label>';
    }
    b.innerHTML = q;
    $(".vw-back", wiz).style.visibility = step === 1 ? "hidden" : "visible";
    var nx = $(".vw-next", wiz);
    nx.textContent = step === 5 ? t("save") : t("next");
    nx.disabled = !canNext;
    $(".vw-skip", wiz).hidden = step !== 5;
    paintEq();
  }
  function paintEq() {
    var e = $("[data-eq]", wiz); if (!e) return;
    var g = gramsOf(draft.w, draft.sys);
    e.textContent = g > 0 ? "= " + num(g, 3) + " " + t("u_g") : "";
    $(".vw-next", wiz).disabled = !(g > 0);
  }
  wiz.addEventListener("click", function (e) {
    var el = e.target.closest("[data-type],[data-k],[data-st]");
    if (el && el.dataset.type) { draft.type = el.dataset.type; step = 2; paintWizard(); focusFirst(); return; }
    if (el && el.dataset.k) { draft.karat = el.dataset.k; step = 4; paintWizard(); return; }
    if (el && el.dataset.st !== undefined) { draft.stones = el.dataset.st === "1"; paintWizard(); if (draft.stones) focusFirst(); return; }
    if (e.target.closest(".vw-back")) { step = Math.max(1, step - 1); paintWizard(); return; }
    if (e.target.closest(".vw-close") || e.target === wiz) { closeWizard(); return; }
    if (e.target.closest(".vw-skip")) { draft.year = null; draft.paid = null; finish(); return; }
    if (e.target.closest(".vw-next")) { if (step === 5) finish(); else { step++; paintWizard(); focusFirst(); } }
  });
  function focusFirst() { setTimeout(function () { var f = $(".vw-body input, .vw-body button", wiz); if (f) f.focus(); }, 20); }
  wiz.addEventListener("input", function (e) {
    var el = e.target;
    if (el.dataset.u) { (el.dataset.p === "w" ? draft.w : draft.sw)[el.dataset.u] = el.value; paintEq(); }
    if (el.hasAttribute("data-paid")) draft.paid = parseFloat(el.value) || null;
    if (el.hasAttribute("data-label")) draft.label = el.value;
  });
  wiz.addEventListener("change", function (e) {
    var el = e.target;
    if (el.hasAttribute("data-sys")) { draft.sys = el.value; draft.w = {}; draft.sw = {}; paintWizard(); focusFirst(); }
    if (el.hasAttribute("data-year")) draft.year = parseInt(el.value, 10) || null;
  });
  wiz.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeWizard();
    if (e.key === "Enter" && e.target.tagName === "INPUT") { e.preventDefault(); var n = $(".vw-next", wiz); if (!n.disabled) n.click(); }
  });
  function finish() {
    var it = { id: uid(), type: draft.type, label: draft.label.trim(), grams: gramsOf(draft.w, draft.sys), stone: draft.stones ? gramsOf(draft.sw, draft.sys) : 0,
      karat: draft.karat, entered: { sys: draft.sys, w: draft.w }, year: draft.year, paid: draft.paid };
    items.push(it); saveLocal(items); closeWizard(); render(true);
    if (session) sb("/rest/v1/holdings", { method: "POST", headers: { Prefer: "return=representation" }, body: JSON.stringify(toRow(it)) }, true)
      .then(function (rows) { if (rows && rows[0]) { it.id = rows[0].id; saveLocal(items); } }).catch(function () {});
  }

  /* ---------------- dashboard ---------------- */
  var dash = $("#v-dash"), emptyEl = $("#v-empty");
  var shownTotal = 0;
  function countTo(el, to, cur) {
    var from = shownTotal, t0 = performance.now(), d = 1100;
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) { el.textContent = money(to, cur); shownTotal = to; return; }
    function f(now) { var k = Math.min(1, (now - t0) / d), e = 1 - Math.pow(1 - k, 3); el.textContent = money(from + (to - from) * e, cur); if (k < 1) requestAnimationFrame(f); else shownTotal = to; }
    requestAnimationFrame(f);
  }
  function render(animate) {
    var list = items;
    emptyEl.hidden = list.length > 0; dash.hidden = list.length === 0;
    var nx = $("#v-next"); if (nx) nx.hidden = list.length === 0;
    root.classList.toggle("has-items", list.length > 0);
    $("#v-example").hidden = !example;
    if (!list.length || !SNAP) return;
    var vals = list.map(valueOf), cur = vals[0].cur;
    var tot = { head: 0, shop: 0, exch: 0, cash: 0, intl: 0, pure: 0, grams: 0, gain: 0, paid: 0, hasLocal: vals[0].shop != null };
    vals.forEach(function (v, i) {
      tot.head += v.head; tot.intl += v.intl; tot.pure += v.pure; tot.grams += list[i].grams;
      if (v.shop != null) { tot.shop += v.shop; tot.exch += v.exch; tot.cash += v.cash; }
      if (v.gain != null) { tot.gain += v.gain; tot.paid += list[i].paid; }
    });
    // hero
    var big = $("#v-total");
    if (animate || !shownTotal) countTo(big, tot.head, cur); else big.textContent = money(tot.head, cur);
    $("#v-basis").textContent = tot.hasLocal ? t("at_shop") : t("at_intl");
    var chg = SNAP.prevUsdPerOz ? (SNAP.usdPerOz / SNAP.prevUsdPerOz - 1) : 0;
    $("#v-change").innerHTML = tot.hasLocal
      ? esc(t("v_intl")) + ': <span class="chg chg-' + (chg < 0 ? "down" : "up") + '">' + (chg < 0 ? "▼ " : "▲ ") + num(Math.abs(chg * 100), 2) + "%</span> " + esc(t("today"))
      : '<span class="chg chg-' + (chg < 0 ? "down" : "up") + '">' + (chg < 0 ? "▼ " : "▲ ") + money(Math.abs(tot.intl * chg / (1 + chg)), cur) + " (" + num(Math.abs(chg * 100), 2) + "%)</span> " + esc(t("today"));
    $("#v-pure").textContent = num(tot.pure, 2) + " " + t("u_g");
    $("#v-weight").textContent = fmtWeight(tot.grams);
    $("#v-count").textContent = num(list.length, 0) + " " + t("pieces");
    $("#v-gain").hidden = !tot.paid;
    if (tot.paid) $("#v-gain").innerHTML = '<span class="chg chg-' + (tot.gain < 0 ? "down" : "up") + '">' + (tot.gain < 0 ? "▼ " : "▲ ") + money(Math.abs(tot.gain), cur) + " (" + num(Math.abs(tot.gain / tot.paid * 100), 1) + "%)</span> " + esc(t("gain"));
    // value comparison
    var rows = tot.hasLocal ? [["v_shop", tot.shop], ["v_exch", tot.exch], ["v_cash", tot.cash], ["v_intl", tot.intl]] : [["v_intl", tot.intl]];
    var maxv = Math.max.apply(null, rows.map(function (r) { return r[1]; }));
    $("#v-compare").innerHTML = rows.map(function (r, i) {
      return '<div class="vc-row"><span class="vc-l">' + esc(t(r[0])) + '</span><span class="vc-bar"><i style="width:' + (r[1] / maxv * 100).toFixed(1) + '%;animation-delay:' + (i * 90) + 'ms"></i></span><b>' + money(r[1], cur) + "</b></div>";
    }).join("") + (tot.hasLocal ? "" : perGramList(list, cur) + '<p class="v-note">' + esc(t("no_local")) + "</p>");
    // items
    $("#v-items").innerHTML = list.map(function (it, i) {
      var v = vals[i], share = tot.head ? v.head / tot.head * 100 : 0;
      var entered = it.entered && it.entered.sys ? fmtWeight(it.grams, it.entered.sys) : fmtWeight(it.grams);
      return '<article class="vi" style="animation-delay:' + (i * 70) + 'ms"><div class="vi-art">' + art(it.type) + '</div><div class="vi-main"><div class="vi-top"><h3>' + esc(it.label || t("t_" + it.type)) +
        '</h3><span class="vi-k">' + esc(karatLabel(it.karat)) + '</span></div><p class="vi-w">' + esc(entered) + " · " + num(it.grams, 2) + " " + esc(t("u_g")) + (it.stone ? " · " + esc(t("stones_lbl")) + " " + num(it.stone, 2) + " " + esc(t("u_g")) : "") +
        '</p><div class="vi-v">' + money(v.head, cur) + "</div>" +
        (v.gain != null ? '<p class="vi-g chg chg-' + (v.gain < 0 ? "down" : "up") + '">' + (v.gain < 0 ? "▼ " : "▲ ") + money(Math.abs(v.gain), cur) + " " + esc(t("gain")) + "</p>" : "") +
        '<div class="vi-share"><i style="width:' + share.toFixed(1) + '%"></i></div><p class="vi-s">' + num(share, 1) + "% " + esc(t("of_total")) + (v.shop != null ? " · " + esc(t("v_cash")) + ": " + money(v.cash, cur) : "") + "</p></div>" +
        (example ? "" : '<button type="button" class="vi-del" data-del="' + esc(it.id) + '" aria-label="' + esc(t("del")) + '">×</button>') + "</article>";
    }).join("");
    donut(vals, list, tot.head, cur);
    karatBars(vals, list, tot.head, cur);
    zakatCard(tot, cur);
    drawHistory(tot.pure, cur);
    sources();
  }
  function perGramList(list, cur) {
    var seen = {}, fx = fxFor(cur) || 1, g = SNAP.usdPerOz / C.OZT * fx;
    var ks = list.map(function (i) { return i.karat; }).filter(function (k) { if (seen[k] || k === "trad") return false; seen[k] = 1; return true; })
      .sort(function (a, b) { return +b - +a; });
    return '<div class="vpg"><p class="vc-l">' + esc(t("per_g")) + "</p>" + ks.map(function (k) {
      return '<div class="vpg-r"><b>' + esc(karatLabel(k)) + "</b><span>" + money(g * GT.purity(+k), cur, 2) + "</span></div>";
    }).join("") + "</div>";
  }
  var PAL = ["#E4C77F", "#C9A24B", "#A8832F", "#F3DFA6", "#8C6A1E", "#D9B460", "#6E5317", "#EFD594", "#B8923C", "#5B4512"];
  function donut(vals, list, total, cur) {
    var R = 70, CIRC = 2 * Math.PI * R, off = 0;
    var segs = vals.map(function (v, i) {
      var f = total ? v.head / total : 0, len = f * CIRC;
      var s = '<circle r="' + R + '" cx="90" cy="90" fill="none" stroke="' + PAL[i % PAL.length] + '" stroke-width="26" stroke-dasharray="' + Math.max(0, len - 2).toFixed(2) + " " + CIRC.toFixed(2) + '" stroke-dashoffset="' + (-off).toFixed(2) + '" transform="rotate(-90 90 90)" class="vd-seg" style="animation-delay:' + (i * 80) + 'ms"><title>' + esc(list[i].label || t("t_" + list[i].type)) + "</title></circle>";
      off += len; return s;
    }).join("");
    $("#v-donut").innerHTML = '<svg viewBox="0 0 180 180" role="img" aria-label="' + esc(t("by_item")) + '">' + segs + '<text x="90" y="86" text-anchor="middle" class="vd-n">' + num(list.length, 0) + '</text><text x="90" y="106" text-anchor="middle" class="vd-l">' + esc(t("pieces")) + "</text></svg>";
    $("#v-legend").innerHTML = list.map(function (it, i) {
      return '<li><i style="background:' + PAL[i % PAL.length] + '"></i><span>' + esc(it.label || t("t_" + it.type)) + "</span><b>" + num(total ? vals[i].head / total * 100 : 0, 1) + "%</b></li>";
    }).join("");
  }
  function karatBars(vals, list, total, cur) {
    var by = {};
    list.forEach(function (it, i) { by[it.karat] = (by[it.karat] || 0) + vals[i].head; });
    var ks = Object.keys(by).sort(function (a, b) { return (b === "trad" ? 0 : +b) - (a === "trad" ? 0 : +a); });
    var max = Math.max.apply(null, ks.map(function (k) { return by[k]; }));
    $("#v-karats").innerHTML = ks.map(function (k) {
      return '<div class="vk-row"><b>' + esc(karatLabel(k)) + '</b><span class="vk-bar"><i style="width:' + (by[k] / max * 100).toFixed(1) + '%"></i></span><span class="vk-v">' + money(by[k], cur) + "</span></div>";
    }).join("");
  }
  function zakatCard(tot, cur) {
    var nisab = 85, due = tot.pure >= nisab;
    var pct = Math.min(100, tot.pure / nisab * 100);
    $("#v-zakat").innerHTML = '<div class="vz-meter"><i style="width:' + pct.toFixed(1) + '%"></i><span style="left:100%"></span></div>' +
      '<p class="vz-line"><b>' + num(tot.pure, 2) + " / " + num(nisab, 0) + " " + esc(t("u_g")) + "</b></p>" +
      '<p class="vz-res">' + esc(due ? t("zakat_due", { v: money(tot.intl * 0.025, cur) }) : t("zakat_no")) + '</p><p class="v-note">' + esc(t("zakat_note")) + "</p>";
  }
  function drawHistory(pure, cur) {
    var fig = $("#v-hist"); if (!fig || !HIST) return;
    var fx = fxFor(cur) || 1;
    var cut = Date.now() - 365 * 86400000;
    var pts = HIST.filter(function (p) { return p.d.getTime() >= cut; }).map(function (p) { return { d: p.d, v: pure * p.p / C.OZT * fx }; });
    if (pts.length < 2) return;
    var W = fig.clientWidth, H = fig.clientHeight, pad = 10, min = Infinity, max = -Infinity;
    pts.forEach(function (p) { min = Math.min(min, p.v); max = Math.max(max, p.v); });
    var sp = (max - min) || 1; min -= sp * 0.1; max += sp * 0.1;
    var X = function (i) { return pad + i * (W - 2 * pad) / (pts.length - 1); }, Y = function (v) { return 14 + (max - v) * (H - 40) / (max - min); };
    var line = pts.map(function (p, i) { return (i ? "L" : "M") + X(i).toFixed(1) + " " + Y(p.v).toFixed(1); }).join("");
    var first = pts[0].v, last = pts[pts.length - 1].v, ch = (last / first - 1) * 100;
    fig.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + esc(t("history")) + '"><defs><linearGradient id="vh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4C77F" stop-opacity=".55"/><stop offset="1" stop-color="#E4C77F" stop-opacity="0"/></linearGradient></defs>' +
      '<path d="' + line + "L" + X(pts.length - 1) + " " + (H - 24) + "L" + X(0) + " " + (H - 24) + 'Z" fill="url(#vh)"/><path d="' + line + '" fill="none" stroke="#E4C77F" stroke-width="2.5" class="vh-line"/>' +
      '<circle cx="' + X(pts.length - 1) + '" cy="' + Y(last) + '" r="5" fill="#E4C77F" class="vh-dot"/>' +
      '<text x="' + pad + '" y="' + (H - 6) + '" class="vh-t">' + esc(pts[0].d.toLocaleDateString(loc(), { month: "short", year: "numeric" })) + '</text><text x="' + (W - pad) + '" y="' + (H - 6) + '" text-anchor="end" class="vh-t">' + esc(t("today")) + "</text></svg>";
    $("#v-hist-chg").innerHTML = '<span class="chg chg-' + (ch < 0 ? "down" : "up") + '">' + (ch < 0 ? "▼ " : "▲ ") + num(Math.abs(ch), 1) + "%</span> · 12M";
    $("#v-hist-note").textContent = t("hist_note", { cur: cur });
  }
  function sources() {
    var d = SNAP.updated ? SNAP.updated.toLocaleString(loc(), { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }) : "";
    var s = SNAP.status === "live" ? t("src_intl", { src: "xaus.com", d: d }) : SNAP.status === "reported" ? t("src_intl", { src: "Gold Market Signal brief", d: d }) : "";
    if (LOCAL_AT) {
      /* The date shown is the day the body's rate takes effect ("announced"), never the day our file was updated.
         Deductions are credited to the body only when it published them (local-rates.json "deductions" or DEDUCT). */
      var sourced = DEDUCT[country()], dd = sourced || { exch: 10, cash: 15 };
      s = t(sourced ? "src_local" : "src_local_ex", { src: LOCAL_SRC, d: (LOCAL_DAY || LOCAL_AT).toLocaleDateString(loc(), { day: "numeric", month: "short", year: "numeric" }), x: num(dd.exch, 0), s: num(dd.cash, 0) }) + " " + s;
    }
    if (LOCAL["22"] && !LOCAL["24"] && items.some(function (i) { return i.karat === "24"; })) s += " " + t("est24");
    $("#v-src").textContent = s;
    $("#v-live").hidden = SNAP.status !== "live";
  }

  /* ---------------- account box ---------------- */
  function paintAccount() {
    var box = $("#v-account");
    if (session) {
      box.innerHTML = '<div class="va-in"><span class="va-dot"></span><div><b>' + esc(t("signed")) + "</b><small>" + esc(session.email || "") + '</small></div><button type="button" class="btn btn-line va-out">' + esc(t("signout")) + "</button></div>";
    } else {
      box.innerHTML = '<h3>' + esc(t("save_t")) + "</h3><p>" + esc(t("save_b")) + '</p><form class="va-form"><label class="sr" for="va-e">' + esc(t("email")) + '</label><input id="va-e" type="email" required autocomplete="email" placeholder="' + esc(t("email")) + '"><button class="btn" type="submit">' + esc(t("send")) + '</button></form><p class="va-msg" role="status"></p>';
    }
  }
  root.addEventListener("submit", function (e) {
    if (!e.target.classList.contains("va-form")) return;
    e.preventDefault();
    var email = $("#va-e").value.trim(), msg = $(".va-msg"), btn = $(".va-form .btn");
    if (!email) return;
    btn.disabled = true;
    var back = location.origin + location.pathname;
    fetch(SB_URL + "/auth/v1/otp?redirect_to=" + encodeURIComponent(back), { method: "POST", headers: sbHeaders(false),
      body: JSON.stringify({ email: email, create_user: true, data: { country: country(), language: GT.lang || "en" } }) })
      .then(function (r) { if (!r.ok) throw new Error(r.status); msg.textContent = t("sent"); })
      .catch(function () { msg.textContent = "Something went wrong. Please try again in a few minutes."; })
      .then(function () { btn.disabled = false; });
  });
  root.addEventListener("click", function (e) {
    if (e.target.closest(".va-out")) { saveSession(null); paintAccount(); return; }
    if (e.target.closest("[data-add]")) { openWizard(); return; }
    if (e.target.closest("[data-example]")) { loadExample(); return; }
    if (e.target.closest("[data-clear-ex]")) { example = false; items = loadLocal(); render(true); if (!items.length) openWizard(); return; }
    var d = e.target.closest("[data-del]");
    if (d) {
      var id = d.dataset.del;
      items = items.filter(function (i) { return i.id !== id; }); saveLocal(items); render();
      if (session && String(id).charAt(0) !== "l") sb("/rest/v1/holdings?id=eq." + encodeURIComponent(id), { method: "DELETE" }, true).catch(function () {});
    }
  });

  /* Example: the Bangladesh family described by the owner */
  function loadExample() {
    var bd = country() === "BD";
    example = true;
    items = bd ? [
      { id: "e1", type: "necklace", label: "", grams: 11.664 + 0.729 + 3 * 0.1215, stone: 0, karat: "21", entered: { sys: "bd" } },
      { id: "e2", type: "ring", label: "", grams: 2 * 0.729, stone: 0, karat: "21", entered: { sys: "bd" } },
      { id: "e3", type: "bangle", label: "", grams: 12 * 0.729, stone: 0, karat: "22", entered: { sys: "bd" } },
      { id: "e4", type: "bracelet", label: "", grams: 11.664, stone: 0, karat: "22", entered: { sys: "bd" } }
    ] : [
      { id: "e1", type: "necklace", label: "", grams: 24, stone: 0, karat: "22", entered: {} },
      { id: "e2", type: "ring", label: "", grams: 4.5, stone: 0.4, karat: "18", entered: {} },
      { id: "e3", type: "bangle", label: "", grams: 18, stone: 0, karat: "22", entered: {} },
      { id: "e4", type: "coin", label: "", grams: 7.98, stone: 0, karat: "22", entered: {} },
      { id: "e5", type: "bar", label: "", grams: 10, stone: 0, karat: "24", entered: {} }
    ];
    shownTotal = 0; render(true);
    $("#v-dash").scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function paintStatic() {
    $$("[data-v]").forEach(function (el) { el.textContent = t(el.getAttribute("data-v")); });
  }

  /* ---------------- start ---------------- */
  readHashSession();
  paintStatic(); paintAccount();
  Promise.all([GT.loadPrices(), loadLocalRates(), GT.loadHistory().catch(function () { return null; })]).then(function (r) {
    SNAP = r[0];
    if (r[2] && r[2].points) HIST = r[2].points;
    render(true);
    if (location.hash === "#example") loadExample();
    if (session) syncFromServer().catch(function () {});
  });
  document.addEventListener("gt:lang", function () { paintStatic(); paintAccount(); if (!wiz.hidden) paintWizard(); render(); });
  document.addEventListener("gt:country", function () { loadLocalRates().then(function () { render(true); }); });
  var ro = new ResizeObserver(function () { if (SNAP && items.length) drawHistory(items.map(valueOf).reduce(function (s, v) { return s + v.pure; }, 0), currency()); });
  if ($("#v-hist")) ro.observe($("#v-hist"));
})();
