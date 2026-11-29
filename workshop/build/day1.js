const { newDeck, HEX, W, M } = require("./lib");
const P = require("./prompts");
const all = [...P.day1, ...P.day2];
const pn = (...ids) => ids.map((id) => { const p = all.find((x) => x.id === id); return `[${p.id}] ${p.title}\nالأداة: ${p.tool}\nالإعدادات: ${p.settings}\nالبرومبت:\n${p.prompt}`; }).join("\n\n");

async function cover(d, dayLabel, dayTitle, iconName) {
  const { pres, C, T } = d;
  const s = pres.addSlide({ masterName: "COVER" });
  s.addShape(pres.shapes.OVAL, { x: -1.2, y: 3.6, w: 5.2, h: 5.2, fill: { color: C.accent1 }, line: { color: C.accent1 } });
  s.addShape(pres.shapes.OVAL, { x: 2.6, y: 0.7, w: 2.2, h: 2.2, fill: { color: C.accent2 }, line: { color: C.accent2 } });
  s.addShape(pres.shapes.OVAL, { x: 0.8, y: 0.9, w: 0.8, h: 0.8, fill: { color: C.accent3 }, line: { color: C.accent3 } });
  s.addShape(pres.shapes.OVAL, { x: 4.4, y: 4.9, w: 0.55, h: 0.55, fill: { color: C.accent4 }, line: { color: C.accent4 } });
  s.addImage({ data: await d.icon(iconName, "FFFFFF"), x: 0.75, y: 5.0, w: 1.5, h: 1.5 });
  s.addImage({ data: await d.icon("FaFilm", "FFFFFF"), x: 3.25, y: 1.35, w: 0.9, h: 0.9 });
  T(s, "ورشة زيانه", { x: 5.3, y: 1.2, w: W - 5.3 - M, h: 1.4, fontSize: 66, bold: true, color: C.background1 });
  T(s, "من الفكرة إلى الإعلان بالذكاء الاصطناعي", { x: 5.3, y: 2.65, w: W - 5.3 - M, h: 0.7, fontSize: 26, color: C.background1 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: W - M - 5.6, y: 3.9, w: 5.6, h: 0.85, rectRadius: 0.42, fill: { color: C.accent3 }, line: { color: C.accent3 } });
  T(s, dayLabel, { x: W - M - 5.6, y: 3.9, w: 5.6, h: 0.85, fontSize: 26, bold: true, color: C.text2, align: "center", valign: "middle" });
  T(s, dayTitle, { x: 5.3, y: 5.0, w: W - 5.3 - M, h: 0.7, fontSize: 22, color: C.accent3 });
  d.dots(W - M - 0.7, 6.6, 0.18).forEach((o) => s.addShape(pres.shapes.OVAL, o.ellipse));
  return s;
}

async function closing(d, title, lines, iconName) {
  const { pres, C, T } = d;
  pres.addSection({ title: "الختام" });
  const s = pres.addSlide({ masterName: "COVER", sectionTitle: "الختام" });
  s.addShape(pres.shapes.OVAL, { x: 1.0, y: 1.5, w: 4.2, h: 4.2, fill: { color: C.accent3 }, line: { color: C.accent3 } });
  s.addImage({ data: await d.icon(iconName, HEX.dk2), x: 2.25, y: 2.75, w: 1.7, h: 1.7 });
  s.addShape(pres.shapes.OVAL, { x: 4.6, y: 1.1, w: 0.7, h: 0.7, fill: { color: C.accent2 }, line: { color: C.accent2 } });
  s.addShape(pres.shapes.OVAL, { x: 0.7, y: 5.4, w: 0.5, h: 0.5, fill: { color: C.accent1 }, line: { color: C.accent1 } });
  T(s, title, { x: 6.0, y: 1.7, w: W - 6.0 - M, h: 1.3, fontSize: 48, bold: true, color: C.background1 });
  T(s, d.bullets(lines, { color: C.background1 }), { x: 6.0, y: 3.2, w: W - 6.0 - M, h: 2.6, fontSize: 20, paraSpaceAfter: 10 });
  return s;
}

(async () => {
  const d = newDeck("ورشة زيانه · اليوم الأول");
  const { pres, C, T, slide, section, cards, flow, mediaBox, compare, bullets } = d;
  let S;

  // ---------- Intro ----------
  pres.addSection({ title: "البداية" });
  S = "البداية";
  const c = await cover(d, "اليوم الأول", "العين المبدعة · القصة · ميلاد الصور", "FaEye");
  c.addNotes("رحّبي بالمتدربين وعرّفي بنفسك وبـ «زيانه». اليوم نبني الأساس: كيف يفكر الذكاء الاصطناعي، كيف نختار نوع الإعلان، كيف نكتب الأمر والقصة، وكيف نولّد صور إعلان كامل.");

  let s = slide("CONTENT", S, "أهلًا بكم في استوديو زيانه", "الورشة مصممة للمبتدئين. ما نحتاج خبرة تصميم أو برمجة، نحتاج فضول وجوال أو لابتوب.");
  await cards(s, [
    { icon: "FaSmile", title: "للمبتدئين", body: "نبدأ من الصفر وبخطوات بسيطة، وكل شي بالتطبيق." },
    { icon: "FaStore", title: "لأصحاب المشاريع", body: "سوِّ إعلان محلك أو منتجك بنفسك وبتكلفة بسيطة." },
    { icon: "FaVideo", title: "لصناع المحتوى", body: "ارفع مستوى فيديوهاتك وخلّها سينمائية." },
  ], { y0: 1.6, h: 3.4 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.35, w: W - 2 * M, h: 1.0, rectRadius: 0.5, fill: { color: C.text2 }, line: { color: C.text2 } });
  T(s, [{ text: "هدفنا: ", options: { bold: true, color: C.accent3 } }, { text: "تطلع من الورشة بإعلان عُماني سينمائي من صنعك، من الفكرة لين النشر", options: { color: C.background1 } }], { x: M + 0.4, y: 5.35, w: W - 2 * M - 0.8, h: 1.0, fontSize: 20, valign: "middle" });

  s = slide("CONTENT", S, "رحلتنا في يومين", "اليوم الأول للعين والصورة، واليوم الثاني للحركة والصوت والمونتاج.");
  const cw = (W - 2 * M - 0.4) / 2;
  const days = [
    { x: M + cw + 0.4, col: C.accent1, tag: "اليوم الأول · العين والصورة", ic: "FaEye", items: ["الذكاء الاصطناعي ببساطة", "أنواع الإعلانات والمستويات الأربعة", "الكلام مع الآلة: هندسة الأوامر", "العين المبدعة وبنك الأفكار العمانية", "من الفكرة إلى القصة: السكربت", "ميلاد الصور وتثبيت الشخصية"] },
    { x: M, col: C.accent2, tag: "اليوم الثاني · الحركة والصوت", ic: "FaFilm", items: ["ميلاد الفيديو وأدواته", "برومبت الفيديو وحركات الكاميرا", "الصوت العربي والحوار والموسيقى", "التعديل بالذكاء الاصطناعي", "مونتاج CapCut", "تطبيقات لأصحاب المشاريع وخطة ما بعد الورشة"] },
  ];
  for (const dd of days) {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: dd.x, y: 1.6, w: cw, h: 5.0, rectRadius: 0.15, fill: { color: C.background2 }, line: { color: C.background2 } });
    await d.iconCircle(s, dd.x + cw - 0.3 - 0.8, 1.85, 0.8, dd.ic, dd.col);
    T(s, dd.tag, { x: dd.x + 0.3, y: 1.9, w: cw - 1.5, h: 0.7, fontSize: 22, bold: true, valign: "middle" });
    T(s, bullets(dd.items), { x: dd.x + 0.4, y: 2.9, w: cw - 0.8, h: 3.5, fontSize: 17, paraSpaceAfter: 9 });
  }

  s = slide("CONTENT", S, "وش بتطلع فيه من الورشة؟");
  await cards(s, [
    { icon: "FaRobot", title: "تفهم الآلة", body: "كيف يولّد الذكاء الاصطناعي الصورة والفيديو والصوت." },
    { icon: "FaBullseye", title: "تختار صح", body: "نوع الإعلان والأسلوب المناسب لهدفك وجمهورك." },
    { icon: "FaKeyboard", title: "تكتب أوامر قوية", body: "للصور والفيديو والصوت." },
    { icon: "FaPen", title: "تكتب سكربت", body: "قصة قصيرة تشد من أول 3 ثواني." },
    { icon: "FaLayerGroup", title: "تبني سستم إنتاج", body: "خطوات مرتبة تربط الصورة بالصوت بالفيديو." },
    { icon: "FaRocket", title: "تنشر إعلانك", body: "مونتاج وتصدير جاهز للسوشل ميديا." },
  ], { cols: 3, h: 5.0 });

  s = slide("CONTENT", S, "قبل ما نبدأ: أخلاقيات الصنعة", "نقطة مهمة: المسؤولية على صاحب المحتوى. نشجع الإبداع، بس باحترام.");
  await cards(s, [
    { icon: "FaShieldAlt", title: "أنت المسؤول", body: "صاحب المحتوى يتحمل مسؤوليته القانونية والأخلاقية كاملة." },
    { icon: "FaUserFriends", title: "احترم الناس", body: "لا تستخدم وجه أو صوت أحد بدون إذنه." },
    { icon: "FaFeatherAlt", title: "استلهم ولا تنسخ", body: "خذ روح الفكرة واصنع شي يخصك." },
    { icon: "FaCheck", title: "كن واضح", body: "وضّح إن المحتوى مصنوع بالذكاء الاصطناعي متى ما احتاج." },
  ], { cols: 2, h: 5.0 });

  // ---------- Section 1 ----------
  S = "الذكاء الاصطناعي ببساطة";
  await section(S, 1, "الذكاء الاصطناعي ببساطة", "كيف يولّد الصورة والفيديو والصوت، ووش تغيّر في عالم الإعلان", "FaRobot", 3);

  s = slide("CONTENT", S, "كيف يولّد الذكاء الاصطناعي؟", "المثال العماني: دخان اللبان. يطلع عشوائي، والذكاء الاصطناعي تعلّم كيف «يشكّله» خطوة خطوة لين يصير الصورة اللي طلبتها. تعلّم هالمهارة بالعكس: أخذ ملايين الصور وغطّاها بالضوضاء، وبعدها تعلّم يشيلها.");
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 1.55, w: W - 2 * M, h: 1.25, rectRadius: 0.15, fill: { color: C.text2 }, line: { color: C.text2 } });
  await d.iconCircle(s, W - M - 0.3 - 0.8, 1.77, 0.8, "FaFire", C.accent3, HEX.dk2);
  T(s, [{ text: "مثل دخان اللبان: ", options: { bold: true, color: C.accent3 } }, { text: "يبدأ من ضوضاء عشوائية، ويشكّلها خطوة خطوة لين تصير الصورة اللي طلبتها", options: { color: C.background1 } }], { x: M + 0.4, y: 1.55, w: W - 2 * M - 1.7, h: 1.25, fontSize: 20, valign: "middle" });
  await cards(s, [
    { icon: "FaImage", title: "الصورة", body: "ما يدوّر صورة جاهزة. يبدأ من نقاط عشوائية ويشيل الضوضاء لين تبان الصورة." },
    { icon: "FaVideo", title: "الفيديو", body: "نفس الطريقة، بس يولّد إطارات مترابطة ويتوقع الحركة من إطار للثاني." },
    { icon: "FaWaveSquare", title: "الصوت", body: "تعلّم من ملايين الساعات شكل الموجات، وينحتها من ضوضاء صوتية." },
  ], { y0: 3.1, h: 3.45 });

  s = slide("CONTENT", S, "شوف بنفسك: من الدخان إلى نزوى", pn("V1"));
  await mediaBox(s, { x: 3.2, y: 1.55, w: 8.9, h: 5.0, id: "V1", label: "ضعي هنا فيديو «من دخان اللبان إلى صورة» · البرومبت في الملاحظات" });
  T(s, bullets(["دخان عشوائي", "يتشكل تدريجيًا", "مشهد واضح"]), { x: M, y: 2.2, w: 2.3, h: 2.5, fontSize: 16, paraSpaceAfter: 12 });

  s = slide("CONTENT", S, "وش تغيّر في صناعة الإعلان؟", "الرسالة: الأداة صارت بيد الكل، فالفرق صار في الفكرة والذوق.");
  await cards(s, [
    { icon: "FaCoins", title: "تكلفة أقل", body: "مشاهد كانت تحتاج ميزانيات ضخمة، صارت بتكلفة بسيطة." },
    { icon: "FaClock", title: "وقت أقصر", body: "أيام التصوير صارت ساعات." },
    { icon: "FaUserTie", title: "شخص واحد = استوديو", body: "فريق صغير يطلع شغل بجودة الشركات الكبيرة." },
    { icon: "FaLanguage", title: "اللغة ما عادت حاجز", body: "دبلجة لأي لغة مع مزامنة الشفايف." },
  ], { cols: 4, h: 3.3 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.25, w: W - 2 * M, h: 1.1, rectRadius: 0.55, fill: { color: C.accent3 }, line: { color: C.accent3 } });
  T(s, "دورك أنت: الفكرة والذوق والإخراج، والآلة تنفّذ", { x: M, y: 5.25, w: W - 2 * M, h: 1.1, fontSize: 24, bold: true, color: C.text2, align: "center", valign: "middle" });

  // ---------- Section 2 ----------
  S = "أنواع الإعلانات";
  await section(S, 2, "أنواع الإعلانات", "اختر الهدف والتقنية والأسلوب قبل ما تفتح أي أداة", "FaBullseye", 1);

  s = slide("CONTENT", S, "معادلة أي فيديو في العالم", "حللوا مع المتدربين أي إعلان يعرفونه بهالثلاث أسئلة: ليش انصنع؟ كيف انصنع؟ وش شكله البصري؟");
  const eq = [["الهدف", "ليش انصنع؟", "إعلان · تعليم · قصة", "FaBullseye", C.accent1], ["التقنية", "كيف انصنع؟", "تصوير · ذكاء اصطناعي · موشن", "FaCogs", C.accent4], ["الأسلوب البصري", "وش شكله؟", "سينمائي · وثائقي · كرتون 3D", "FaPalette", C.accent2]];
  const ew = 3.1, eg = 0.85, ex0 = W - M - ew;
  for (let i = 0; i < 3; i++) {
    const x = ex0 - i * (ew + eg);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: ew, h: 3.0, rectRadius: 0.15, fill: { color: C.background2 }, line: { color: C.background2 } });
    await d.iconCircle(s, x + (ew - 0.85) / 2, 1.8, 0.85, eq[i][3], eq[i][4]);
    T(s, eq[i][0], { x: x + 0.2, y: 2.75, w: ew - 0.4, h: 0.55, fontSize: 22, bold: true, align: "center" });
    T(s, eq[i][1], { x: x + 0.2, y: 3.3, w: ew - 0.4, h: 0.45, fontSize: 16, align: "center", color: C.text2 });
    T(s, eq[i][2], { x: x + 0.2, y: 3.8, w: ew - 0.4, h: 0.6, fontSize: 14, align: "center" });
    if (i < 2) T(s, "+", { x: x - eg, y: 2.6, w: eg, h: 0.8, fontSize: 44, bold: true, color: C.accent3, align: "center", valign: "middle" });
  }
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.0, w: W - 2 * M, h: 1.4, rectRadius: 0.15, fill: { color: C.text2 }, line: { color: C.text2 } });
  T(s, [{ text: "مثال: ", options: { bold: true, color: C.accent3 } }, { text: "إعلان + ذكاء اصطناعي + أسلوب سينمائي = إعلان سينمائي لعطر عماني بخلاصة اللبان", options: { color: C.background1 } }], { x: M + 0.4, y: 5.0, w: W - 2 * M - 0.8, h: 1.4, fontSize: 20, valign: "middle" });

  s = slide("CONTENT", S, "أنواع الإعلانات بأمثلة عُمانية", "اطلبي من كل متدرب يختار نوع واحد ويكتب فكرة لمشروع يعرفه.");
  await cards(s, [
    { icon: "FaRocket", title: "إطلاق منتج", body: "عطر جديد بخلاصة اللبان الظفاري" },
    { icon: "FaCrown", title: "التعريف بالعلامة", body: "قصة محل حلوى عماني من 1970" },
    { icon: "FaGift", title: "العروض والمواسم", body: "عروض العيد والعيدية" },
    { icon: "FaLightbulb", title: "مشكلة ← حل", body: "الضيوف وصلوا والقهوة خلصت!" },
    { icon: "FaExchangeAlt", title: "قبل وبعد", body: "تجديد مجلس البيت" },
    { icon: "FaStar", title: "آراء الزبائن", body: "تجارب حقيقية مع مطعم شوا" },
    { icon: "FaMountain", title: "أسلوب حياة", body: "صباح في الجبل الأخضر مع فنجان قهوة" },
    { icon: "FaMobileAlt", title: "UGC", body: "بنت تصوّر تجربتها مع منتج عناية بجوالها" },
  ], { cols: 4, h: 5.0, iconD: 0.6, titleSize: 17, bodySize: 14 });

  s = slide("CONTENT", S, "كيف بتروي القصة صوتيًا؟", "اسألوا قبل أي فيديو: من اللي بيتكلم؟ الشخصية نفسها، ولا راوي، ولا الاثنين؟");
  await cards(s, [
    { icon: "FaComments", title: "A-Roll · الشخصية تتكلم", body: "الصوت طالع من الشخصيات داخل المشهد.\nمثال: صاحب مطعم يرحب بالزباين ويعرّف بأطباقه." },
    { icon: "FaMicrophone", title: "B-Roll · تعليق صوتي", body: "راوي يحكي، واللقطات تدعم كلامه.\nمثال: وثائقي عن قلعة بهلا بصوت راوي." },
    { icon: "FaRoute", title: "هجين · الاثنين مع بعض", body: "راوي يبدأ، بعدين الشخصية تتكلم، ونرجع للراوي.\nمثال: إعلان سياحي عن خريف صلالة." },
  ], { cols: 3, h: 5.0 });

  s = slide("CONTENT", S, "المستويات الأربعة للإنتاج", "كل ما نزلنا مستوى زاد التحكم والجودة، وزاد الوقت والتكلفة. أي أداة تقدر تستخدمها في أي مستوى.");
  await flow(s, [
    { title: "نص ← فيديو", body: "أسهل وأسرع.\nممتاز لتجربة الأفكار.\nتحكم أقل في الثبات.", color: C.accent1 },
    { title: "صورة ← فيديو", body: "نولّد الصورة أول ونحرّكها.\nثبات أكبر للشخصية والبراند.", color: C.accent4 },
    { title: "إطار ← إطار", body: "نحدد أول وآخر لقطة.\nممتاز لقبل وبعد.", color: C.accent2 },
    { title: "إنتاج متكامل", body: "صور مرجعية + تحريك + تعديل + مونتاج.\nأعلى جودة وأكثر جهد.", color: C.accent6 },
  ], { y: 2.1, h: 3.7 });
  T(s, "سهل وسريع", { x: W - M - 3, y: 6.05, w: 3, h: 0.45, fontSize: 14, bold: true, color: C.accent1 });
  T(s, "تحكم وجودة أعلى", { x: M, y: 6.05, w: 3, h: 0.45, fontSize: 14, bold: true, color: C.accent6, align: "left" });

  // ---------- Section 3 ----------
  S = "الكلام مع الآلة";
  await section(S, 3, "الكلام مع الآلة", "هندسة الأوامر: كيف تحوّل الفكرة اللي في راسك لكلام تفهمه الآلة", "FaKeyboard", 0);

  s = slide("CONTENT", S, "القاعدة الذهبية", "الذكاء الاصطناعي مو قارئ أفكار. هو قارئ تعليمات.");
  compare(s,
    { tag: "أمر ضعيف", color: C.accent2, text: [{ text: "«صورة رجل يشرب قهوة»", options: { bold: true, breakLine: true, fontSize: 20 } }, { text: " ", options: { breakLine: true } }, ...bullets(["ما حدد العمر ولا الملابس", "ما حدد المكان ولا الوقت", "ما حدد الإضاءة ولا الكاميرا", "النتيجة: أي رجل، في أي مكان"]) ] },
    { tag: "أمر قوي", color: C.accent1, size: 16, text: [{ text: "«صورة واقعية لرجل عماني في الثلاثين، بدشداشة بيضاء وكمة، جالس في مجلس تقليدي في نزوى وقت الشروق، ماسك فنجان قهوة عمانية جنب الدلة والتمر. إضاءة ذهبية ناعمة، عدسة 85mm، أسلوب إعلاني فاخر، مقاس 3:4»", options: { bold: true } }] },
    { y: 1.6, h: 3.9 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.75, w: W - 2 * M, h: 0.85, rectRadius: 0.42, fill: { color: C.accent3 }, line: { color: C.accent3 } });
  T(s, "مدخلات رديئة = مخرجات رديئة", { x: M, y: 5.75, w: W - 2 * M, h: 0.85, fontSize: 24, bold: true, color: C.text2, align: "center", valign: "middle" });

  s = slide("CONTENT", S, "وصفة البرومبت: 8 مكونات");
  await cards(s, [
    { icon: "FaUserCircle", title: "الشخصية", body: "العمر، الجنسية، الملابس" },
    { icon: "FaMapMarkerAlt", title: "المكان", body: "مجلس، سوق مطرح، شاطئ" },
    { icon: "FaSun", title: "الوقت", body: "شروق، ظهر، غروب، ليل" },
    { icon: "FaLightbulb", title: "الإضاءة", body: "ذهبية، ناعمة، درامية" },
    { icon: "FaCamera", title: "الكاميرا والعدسة", body: "قريبة، واسعة، 85mm" },
    { icon: "FaPalette", title: "الأسلوب", body: "واقعي، سينمائي، كرتون 3D" },
    { icon: "FaStar", title: "الجودة", body: "تفاصيل عالية، واقعية جدًا" },
    { icon: "FaSlidersH", title: "المقاس", body: "9:16 ريلز · 16:9 يوتيوب" },
  ], { cols: 4, h: 5.0, iconD: 0.6, titleSize: 18, bodySize: 14 });

  s = slide("CONTENT", S, "جرّب بنفسك: نفس الفكرة بأمرين", pn("I1", "I2"));
  const mw = (W - 2 * M - 0.5) / 2;
  await mediaBox(s, { x: M + mw + 0.5, y: 1.6, w: mw, h: 4.4, id: "I1", label: "صورة الأمر الضعيف", kind: "image", color: C.accent2 });
  await mediaBox(s, { x: M, y: 1.6, w: mw, h: 4.4, id: "I2", label: "صورة الأمر القوي", kind: "image", color: C.accent1 });
  T(s, "أمر ضعيف", { x: M + mw + 0.5, y: 6.1, w: mw, h: 0.45, fontSize: 18, bold: true, color: C.accent2, align: "center" });
  T(s, "أمر قوي", { x: M, y: 6.1, w: mw, h: 0.45, fontSize: 18, bold: true, color: C.accent1, align: "center" });

  s = slide("CONTENT", S, "3 أسرار للأوامر", "النماذج الحين تفهمنا أكثر من قبل، فصارت كتابة الأوامر أسهل. الذكاء إنك تعرف متى تحدد ومتى تخلي له الحرية.");
  await cards(s, [
    { icon: "FaMagic", title: "العام أحيانًا أحلى", body: "الأمر البسيط يعطي النموذج حرية يبدع ويفاجئك." },
    { icon: "FaSlidersH", title: "الدقيق يعطيك التحكم", body: "لما تبي نتيجة محددة لبراند أو شخصية." },
    { icon: "FaBalanceScale", title: "الأطول مو الأفضل", body: "المهم المعلومة المفيدة، مو عدد الكلمات." },
  ], { cols: 3, h: 5.0 });

  // ---------- Section 4 ----------
  S = "العين المبدعة";
  await section(S, 4, "العين المبدعة", "التغذية البصرية وبنك الأفكار العمانية", "FaEye", 2);

  s = slide("CONTENT", S, "درّب عينك في 3 خطوات", "القاعدة: أي إعلان كمّلته للنهاية بدون ما تمل، هو درس جديد لك. استلهم الروح ولا تنسخ.");
  await flow(s, [
    { title: "لاحظ", body: "وأنت تتصفح تيك توك وإنستغرام: أي إعلان شدك لين النهاية؟", color: C.accent1 },
    { title: "حلّل", body: "ليش شدني؟ الفكرة؟ حركة الكاميرا؟ الانتقال؟ الصوت؟", color: C.accent4 },
    { title: "احفظ", body: "سوِّ مجلد «مكتبة إلهام» في Pinterest أو جوالك، وارجع له.", color: C.accent2 },
  ], { y: 1.95, h: 2.9 });
  T(s, "كلمات بحث في Pinterest:", { x: M, y: 5.2, w: W - 2 * M, h: 0.45, fontSize: 16, bold: true });
  const chips = ["AI Ads", "Commercial video", "Advertising inspiration", "VFX ads", "Cinematic ad", "Product ad"];
  const chw = (W - 2 * M - 0.2 * 5) / 6;
  chips.forEach((t, i) => {
    const x = W - M - (i + 1) * chw - i * 0.2;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 5.75, w: chw, h: 0.6, rectRadius: 0.3, fill: { color: C.background2 }, line: { color: C.accent1, width: 1.5 } });
    T(s, t, { x, y: 5.75, w: chw, h: 0.6, fontSize: 14, align: "center", valign: "middle", rtlMode: false });
  });

  s = slide("CONTENT", S, "خلّ الخوارزمية تشتغل لك", "الفكرة: حساب مخصص يخلي الخوارزمية تجيب لك كل جديد في الذكاء الاصطناعي بدون ما تدور.");
  await cards(s, [
    { icon: "FaUserAstronaut", title: "حساب جديد", body: "سوِّ حساب إنستغرام وتيك توك مخصص للتعلم بس." },
    { icon: "FaHashtag", title: "ابحث وتابع", body: "AI video · Prompt · #ذكاء_اصطناعي، بالعربي والإنجليزي." },
    { icon: "FaHeart", title: "تفاعل", body: "لايك وتعليق وحفظ على المحتوى اللي يعجبك." },
    { icon: "FaInstagram", title: "زر «مهتم»", body: "النقاط الثلاث تحت الريل ← «مهتم» (Interested)." },
  ], { cols: 4, h: 4.9, titleSize: 18 });

  s = slide("CONTENT", S, "بنك الأفكار العمانية", "أفضل الأفكار تجي من حياتنا اليومية. هذي مواد خام لأي إعلان.");
  const groups = [
    { ic: "FaMoon", col: C.accent1, tag: "مواسم", items: ["رمضان والفوالة", "العيد والعيدية والشوا", "اليوم الوطني 18 نوفمبر", "خريف صلالة", "موسم التبسيل والرطب", "العودة للمدارس"] },
    { ic: "FaMapMarkerAlt", col: C.accent2, tag: "أماكن", items: ["سوق مطرح والكورنيش", "قلعة نزوى وسوقها", "الجبل الأخضر والورد", "وادي شاب", "رمال الشرقية", "خيران مسندم"] },
    { ic: "FaMugHot", col: C.accent4, tag: "عادات وتفاصيل", items: ["القهوة والحلوى للضيف", "اللبان والبخور", "العرس العماني والعزوة", "الخنجر والمصر والكمة", "صيد السردين", "سبلة الجمعة"] },
  ];
  const gw = (W - 2 * M - 0.6) / 3;
  for (let i = 0; i < 3; i++) {
    const g = groups[i], x = W - M - (i + 1) * gw - i * 0.3;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: gw, h: 5.0, rectRadius: 0.15, fill: { color: C.background2 }, line: { color: C.background2 } });
    await d.iconCircle(s, x + gw - 0.3 - 0.7, 1.8, 0.7, g.ic, g.col);
    T(s, g.tag, { x: x + 0.3, y: 1.85, w: gw - 1.3, h: 0.6, fontSize: 22, bold: true, valign: "middle" });
    T(s, bullets(g.items), { x: x + 0.35, y: 2.75, w: gw - 0.7, h: 3.7, fontSize: 17, paraSpaceAfter: 8 });
  }

  s = slide("CONTENT", S, "6 أفكار إعلانات جاهزة", "خلي المتدربين يختارون فكرة وحدة من هني أو من بنك الأفكار لمشروعهم.");
  await cards(s, [
    { icon: "FaSprayCan", title: "«ريحة العيد»", body: "عطر: صباح العيد، البخور، والعيدية بيد الجد." },
    { icon: "FaFire", title: "«الشوا ما يستنى»", body: "مطعم: حفرة الشوا ليلة العيد ولمّة العيلة." },
    { icon: "FaMugHot", title: "«قهوة الضحى»", body: "قهوة: جدة تصب القهوة في فجر الجبل الأخضر." },
    { icon: "FaWater", title: "«خريف بالألوان»", body: "سياحة: ضباب صلالة والشلالات والخضرة." },
    { icon: "FaSchool", title: "«أول يوم مدرسة»", body: "مكتبة: طفل بدشداشته الجديدة وشنطته." },
    { icon: "FaFlag", title: "«18 نوفمبر»", body: "تهنئة اليوم الوطني: أعلام على القلاع والكورنيش." },
  ], { cols: 3, h: 5.0 });

  s = slide("CONTENT", S, "معادلة السيناريو من الحياة اليومية", "PAS: موقف ← مشكلة ← حل. وبعدها اختر الإحساس: مضحك، عاطفي، درامي، أو منطقي.");
  await flow(s, [
    { title: "الموقف", body: "يوم الجمعة، والأهل جايين على الغدا.", color: C.accent1 },
    { title: "المشكلة", body: "الحلوى خلصت، والضيوف على الباب!", color: C.accent2 },
    { title: "الحل (المنتج)", body: "تطبيق حلوى يوصّل خلال 20 دقيقة.", color: C.accent4 },
  ], { y: 1.95, h: 2.7 });
  T(s, "اختر الإحساس:", { x: M, y: 5.0, w: W - 2 * M, h: 0.45, fontSize: 16, bold: true });
  const moods = [["مضحك", C.accent3, "FaSmile"], ["عاطفي ودافي", C.accent5, "FaHeart"], ["درامي", C.accent6, "FaTheaterMasks"], ["منطقي", C.accent4, "FaBalanceScale"]];
  const mwd = (W - 2 * M - 0.9) / 4;
  for (let i = 0; i < 4; i++) {
    const x = W - M - (i + 1) * mwd - i * 0.3;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 5.55, w: mwd, h: 0.85, rectRadius: 0.42, fill: { color: moods[i][1] }, line: { color: moods[i][1] } });
    T(s, moods[i][0], { x, y: 5.55, w: mwd, h: 0.85, fontSize: 18, bold: true, color: i === 0 ? C.text2 : C.background1, align: "center", valign: "middle" });
  }

  // ---------- Section 5 ----------
  S = "من الفكرة إلى القصة";
  await section(S, 5, "من الفكرة إلى القصة", "كتابة سكربت إعلان قصير يشد من أول ثانية", "FaPen", 4);

  s = slide("CONTENT", S, "بناء القصة: بداية · وسط · نهاية", "في الريلز عندك 3 ثواني بس قبل ما يسحب المشاهد. ابدأ بأقوى لقطة أو سؤال أو مفاجأة.");
  await flow(s, [
    { title: "البداية · الخطّاف", body: "0 إلى 3 ثواني\nلقطة أو سؤال يوقف السحب", color: C.accent2 },
    { title: "الوسط · الحكاية", body: "3 إلى 22 ثانية\nالموقف والمشكلة والحل", color: C.accent4 },
    { title: "النهاية · الدعوة", body: "22 إلى 30 ثانية\nالشعار + «اطلب الحين»", color: C.accent1 },
  ], { y: 1.95, h: 3.0, titleSize: 20, bodySize: 16 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.35, w: W - 2 * M, h: 1.0, rectRadius: 0.5, fill: { color: C.text2 }, line: { color: C.text2 } });
  T(s, "إعلان 30 ثانية = 5 إلى 6 مشاهد × 5 ثواني تقريبًا", { x: M, y: 5.35, w: W - 2 * M, h: 1.0, fontSize: 20, bold: true, color: C.background1, align: "center", valign: "middle" });

  s = slide("CONTENT", S, "كتابة عادية ولا سينمائية؟", "الكتابة السينمائية تكتب اللي تشوفه الكاميرا وتسمعه، مو بس المعلومة.");
  compare(s,
    { tag: "كتابة عادية", color: C.accent2, text: [{ text: "«جدة تسوي قهوة وتصبها للعيلة.»", options: { bold: true, fontSize: 22 } }] },
    { tag: "كتابة سينمائية", color: C.accent1, text: bullets(["لقطة واسعة: ضباب الفجر بين مدرجات الجبل الأخضر", "لقطة متوسطة: الجدة تحرك البن في المحماس، والدخان يمر في ضوء الشباك", "لقطة قريبة: القهوة تنصب في الفنجان، والبخار يتصاعد", "صوت: طقطقة البن وصوت الدلة"]) });

  s = slide("CONTENT", S, "سكربت إعلان «قهوة الضحى»", "هذا الإعلان اللي بنطبقه مع بعض على مدار اليومين. المشاهد 1 إلى 4 لها صور (I4 إلى I7) وفيديوهات (V3 إلى V6).");
  const hdr = (t) => ({ text: t, options: { bold: true, color: HEX.lt1, fill: { color: HEX.dk2 }, align: "right", rtlMode: true, fontFace: "Arial" } });
  const cell = (t, o = {}) => ({ text: t, options: { align: "right", rtlMode: true, fontFace: "Arial", ...o } });
  s.addTable([
    [hdr("المشهد"), hdr("الصورة (اللي نشوفه)"), hdr("الصوت"), hdr("المدة")],
    [cell("1", { bold: true }), cell("ضباب الفجر فوق مدرجات الجبل الأخضر"), cell("راوي: «في الجبل الأخضر… الصبح له ريحة ثانية»"), cell("0 إلى 5 ث")],
    [cell("2", { bold: true }), cell("الجدة مريم تحمّس البن على النار"), cell("«ريحة بن يتحمّس على مهل… وهيل…»"), cell("5 إلى 11 ث")],
    [cell("3", { bold: true }), cell("لقطة قريبة: القهوة تنصب في الفنجان"), cell("«…وحكاية جدّة»"), cell("11 إلى 17 ث")],
    [cell("4", { bold: true }), cell("كيس «قهوة الضحى» على صينية خشب"), cell("«قهوة الضحى… من الجبل لفنجانك»"), cell("17 إلى 25 ث")],
    [cell("5", { bold: true }), cell("الشعار + «اطلبها الحين»"), cell("«ضيّف بقهوة تشبهنا» + موسيقى عود"), cell("25 إلى 30 ث")],
  ].map((r) => r.reverse()), { x: M, y: 1.6, w: W - 2 * M, colW: [1.2, 4.6, 4.6, 1.733].reverse(), fontSize: 15, color: HEX.dk1, border: { type: "solid", pt: 1, color: "D5EBE1" }, fill: { color: HEX.lt2 }, rowH: 0.78, valign: "middle" });

  // ---------- Section 6 ----------
  S = "ميلاد الصور";
  await section(S, 6, "ميلاد الصور", "سستم الإنتاج، أدوات الصور، تثبيت الشخصية، وزوايا التصوير", "FaImage", 3);

  s = slide("CONTENT", S, "سستم الإنتاج: 6 خطوات بالترتيب", "الترتيب مهم جدًا. الفكرة تتطور وتتحسن في كل مرحلة.");
  await flow(s, [
    { title: "الإلهام", body: "مرجع بصري", color: C.accent1 },
    { title: "السكربت", body: "الفكرة ← مشاهد", color: C.accent4 },
    { title: "الصور", body: "صور متناسقة لكل مشهد", color: C.accent2 },
    { title: "الصوت", body: "التعليق الصوتي", color: C.accent6 },
    { title: "الفيديو", body: "تحريك الصور", color: C.accent5 },
    { title: "المونتاج", body: "التجميع واللمسة الأخيرة", color: C.accent1 },
  ], { y: 2.2, h: 2.8, titleSize: 18, bodySize: 14 });
  T(s, "اليوم الأول", { x: W - M - 6, y: 5.45, w: 6, h: 0.5, fontSize: 16, bold: true, color: C.accent1, align: "center" });
  T(s, "اليوم الثاني", { x: M, y: 5.45, w: 6, h: 0.5, fontSize: 16, bold: true, color: C.accent2, align: "center" });

  s = slide("CONTENT", S, "أدوات الصور: متى أستخدم أيها؟", "كل هذي الأدوات موجودة داخل Higgsfield، فاشتراك واحد يكفيك للبداية.");
  await cards(s, [
    { icon: "FaMagic", title: "Nano Banana 2", body: "التعديل على الصور، ودمج المراجع، وتثبيت الشخصية." },
    { icon: "FaPen", title: "GPT Image 2", body: "يفهم الأوامر الطويلة، وممتاز للتصاميم والنصوص." },
    { icon: "FaPalette", title: "Midjourney", body: "أقوى أسلوب فني وسينمائي، وخيال واسع." },
    { icon: "FaLayerGroup", title: "Higgsfield", body: "كل الأدوات في مكان واحد، صور وفيديو وصوت." },
  ], { cols: 4, h: 4.95, titleSize: 18 });

  s = slide("CONTENT", S, "توليد ولا تعديل؟");
  compare(s,
    { tag: "تعديل", color: C.accent4, text: bullets(["تبدأ من صورة موجودة", "«غيّر لون الدشداشة للأزرق»", "«خل الوقت غروب»", "يحافظ على نفس الشخصية والمكان"]) },
    { tag: "توليد", color: C.accent1, text: bullets(["تبدأ من الصفر بنص", "حرية وإبداع أكثر", "ممتاز لأول فكرة واستكشاف الأسلوب", "كل مرة نتيجة جديدة"]) });

  s = slide("CONTENT", S, "تثبيت الشخصية: سر الإعلان الناجح", pn("I3"));
  await mediaBox(s, { x: M, y: 1.6, w: 7.2, h: 4.95, id: "I3", label: "ورقة شخصية «الجدة مريم»", kind: "image" });
  T(s, bullets(["ولّد ورقة شخصية: أمام، جنب، ورا", "أرفقها كمرجع في كل مشهد", "انسخ نفس وصف الملابس في كل برومبت", "سمِّ شخصيتك، عشان تثبّت صورتها في بالك"]), { x: M + 7.5, y: 1.8, w: W - 2 * M - 7.5, h: 4.6, fontSize: 18, paraSpaceAfter: 14 });

  s = slide("CONTENT", S, "زوايا التصوير", "كل زاوية تحكي إحساس. نوّع بين الواسعة والقريبة عشان الإعلان يكون حي.");
  await cards(s, [
    { icon: "FaMountain", title: "واسعة (Wide)", body: "تعرّف بالمكان" },
    { icon: "FaUserCircle", title: "متوسطة (Medium)", body: "الشخصية وحركتها" },
    { icon: "FaSearch", title: "قريبة (Close-up)", body: "المشاعر والتفاصيل" },
    { icon: "FaMugHot", title: "ماكرو (Macro)", body: "تفاصيل المنتج" },
    { icon: "FaArrowLeft", title: "منخفضة (Low angle)", body: "قوة وفخامة" },
    { icon: "FaCompass", title: "علوية (Top view)", body: "سفرة وأطباق" },
    { icon: "FaUserFriends", title: "فوق الكتف (OTS)", body: "حوار بين اثنين" },
    { icon: "FaRocket", title: "درون (Drone)", body: "افتتاحية مبهرة" },
  ], { cols: 4, h: 5.0, iconD: 0.6, titleSize: 17, bodySize: 15 });

  s = slide("CONTENT", S, "ستوريبورد «قهوة الضحى»", pn("I4", "I5", "I6", "I7"));
  const sbw = (W - 2 * M - 0.3) / 2, sbh = 2.35;
  const sb = [["I4", "مشهد 1 · فجر الجبل"], ["I5", "مشهد 2 · تحميس البن"], ["I6", "مشهد 3 · صب القهوة"], ["I7", "مشهد 4 · المنتج"]];
  for (let i = 0; i < 4; i++) {
    const r = Math.floor(i / 2), cc = i % 2;
    await mediaBox(s, { x: W - M - (cc + 1) * sbw - cc * 0.3, y: 1.6 + r * (sbh + 0.3), w: sbw, h: sbh, id: sb[i][0], label: sb[i][1], kind: "image", color: d.ACC[i] });
  }

  s = slide("CONTENT", S, "تمرين اليوم", "خلّي كل متدرب يجهز هذي قبل اليوم الثاني. بكرة بنحرّك الصور ونضيف الصوت.");
  await cards(s, [
    { icon: "FaLightbulb", title: "1. اختر فكرتك", body: "من بنك الأفكار العمانية، أو لمشروعك أنت." },
    { icon: "FaPen", title: "2. اكتب السكربت", body: "4 إلى 6 مشاهد: الصورة + الصوت + المدة." },
    { icon: "FaUserCircle", title: "3. ثبّت الشخصية", body: "ولّد ورقة شخصية واحدة." },
    { icon: "FaImage", title: "4. ولّد الصور", body: "صورة لكل مشهد، ونظّمها في Canva." },
  ], { cols: 2, h: 5.0 });

  await closing(d, "خلصنا اليوم الأول!", ["فهمنا كيف تفكر الآلة", "عرفنا أنواع الإعلانات", "كتبنا أوامر وسكربت", "ولّدنا صور إعلاننا", "بكرة: الحركة والصوت"], "FaCheck");

  await d.save("/home/user/Zayana-/workshop/ورشة-زيانه-اليوم-الأول.pptx");
  console.log("day1 ok");
})().catch((e) => { console.error(e); process.exit(1); });
