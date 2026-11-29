const { newDeck, HEX, W, M } = require("./lib");
const { cover, closing, pn } = require("./shared");

(async () => {
  const d = newDeck("ورشة زيانه · اليوم الثاني");
  const { pres, C, T, slide, section, cards, flow, mediaBox, compare, bullets } = d;
  let S, s;

  pres.addSection({ title: "البداية" });
  S = "البداية";
  const c = await cover(d, "اليوم الثاني", "ميلاد الفيديو · الصوت · اللمسة السحرية", "FaFilm");
  c.addNotes("أمس جهزنا الفكرة والسكربت والصور. اليوم نحركها، ونعطيها صوت، ونركبها في إعلان كامل.");

  s = slide("CONTENT", S, "وين وصلنا، ووين بنروح اليوم", "خلي متدرب أو اثنين يعرضون صورهم من تمرين أمس قبل ما نبدأ.");
  const cw = (W - 2 * M - 0.4) / 2;
  const cols = [
    { x: M + cw + 0.4, col: C.accent1, tag: "أمس أنجزنا", ic: "FaCheck", items: ["فهمنا كيف تفكر الآلة", "اخترنا نوع الإعلان والأسلوب", "كتبنا الأوامر والسكربت", "ولّدنا صور المشاهد وثبّتنا الشخصية"] },
    { x: M, col: C.accent2, tag: "اليوم بنسوي", ic: "FaRocket", items: ["نحرّك الصور ونسويها فيديو", "نتقن حركات الكاميرا", "نضيف التعليق الصوتي والموسيقى", "نعدّل بالذكاء الاصطناعي ونمنتج في CapCut", "نطلع بإعلان كامل جاهز للنشر"] },
  ];
  for (const dd of cols) {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: dd.x, y: 1.6, w: cw, h: 5.0, rectRadius: 0.15, fill: { color: C.background2 }, line: { color: C.background2 } });
    await d.iconCircle(s, dd.x + cw - 0.3 - 0.8, 1.85, 0.8, dd.ic, dd.col);
    T(s, dd.tag, { x: dd.x + 0.3, y: 1.9, w: cw - 1.5, h: 0.7, fontSize: 24, bold: true, valign: "middle" });
    T(s, bullets(dd.items), { x: dd.x + 0.4, y: 2.95, w: cw - 0.8, h: 3.4, fontSize: 19, paraSpaceAfter: 12 });
  }

  // ---------- Section 1: video ----------
  S = "ميلاد الفيديو";
  await section(S, 1, "ميلاد الفيديو", "الأدوات، توفير الرصيد، وكتابة برومبت الفيديو", "FaVideo", 1);

  s = slide("CONTENT", S, "أدوات الفيديو", "Higgsfield يجمع أغلب النماذج في مكان واحد. Gemini Omni Flash 1.2 جديد: يطلع فيديو بصوت أصلي لين 15 ثانية، ويعدّل ويمدّد المقاطع.");
  await cards(s, [
    { icon: "FaStar", title: "Omni 1.2", body: "Gemini Omni Flash 1.2، جديد في Higgsfield: فيديو بصوت أصلي، وتعديل وتمديد." },
    { icon: "FaFilm", title: "Seedance 2.0", body: "سينمائي وقوي في المراجع وثبات الشخصية." },
    { icon: "FaRocket", title: "Kling 3.0", body: "حركة طبيعية، وممتاز لتحريك الصور." },
    { icon: "FaGlobe", title: "Veo 3.1", body: "من Google Flow: جودة عالية وصوت وحوار داخل المشهد." },
  ], { cols: 4, h: 3.6, titleSize: 17, bodySize: 14 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.5, w: W - 2 * M, h: 0.95, rectRadius: 0.47, fill: { color: C.text2 }, line: { color: C.text2 } });
  T(s, [{ text: "نصيحة: ", options: { bold: true, color: C.accent3 } }, { text: "ابدأ بأداة وحدة وأتقنها، بعدين جرّب الباقي", options: { color: C.background1 } }], { x: M + 0.4, y: 5.5, w: W - 2 * M - 0.8, h: 0.95, fontSize: 20, valign: "middle" });

  s = slide("CONTENT", S, "وفّر رصيدك", "أغلب الرصيد يروح في التجارب. هذي الطرق تخلي الرصيد يكفي لإعلان كامل.");
  await cards(s, [
    { icon: "FaImage", title: "الصورة أول", body: "صحّح الصورة قبل ما تحركها. الصورة أرخص بواجد." },
    { icon: "FaClock", title: "5 ثواني تكفي", body: "المشهد القصير أرخص وأسهل تتحكم فيه." },
    { icon: "FaSlidersH", title: "جرّب بدقة أقل", body: "720p أو مسودة للتجربة، و1080p للنسخة النهائية." },
    { icon: "FaPen", title: "برومبت واضح", body: "كل ما كان أوضح، قلت المحاولات." },
    { icon: "FaLayerGroup", title: "اشتراك واحد", body: "منصة تجمع الأدوات بدل اشتراكات كثيرة." },
    { icon: "FaSave", title: "احفظ اللي ينجح", body: "سوِّ ملف برومبتات ناجحة وارجع له." },
  ], { cols: 3, h: 5.0 });

  s = slide("CONTENT", S, "أي مستوى أستخدم؟", "رجعنا للمستويات الأربعة من أمس، بس الحين نعرف متى نستخدم كل واحد.");
  const hdr = (t) => ({ text: t, options: { bold: true, color: HEX.lt1, fill: { color: HEX.dk2 }, align: "right", rtlMode: true, fontFace: "Arial" } });
  const cell = (t, o = {}) => ({ text: t, options: { align: "right", rtlMode: true, fontFace: "Arial", ...o } });
  s.addTable([
    [hdr("المستوى"), hdr("متى أستخدمه؟"), hdr("مثال عماني")],
    [cell("نص ← فيديو", { bold: true }), cell("تجربة فكرة بسرعة، أو لقطة عامة بدون شخصية ثابتة"), cell("أمواج على شاطئ الأشخرة وقت الغروب")],
    [cell("صورة ← فيديو", { bold: true }), cell("لما تبي شخصية أو منتج ثابت في كل المشاهد"), cell("الجدة مريم تحمّس البن")],
    [cell("إطار ← إطار", { bold: true }), cell("قبل وبعد، أو انتقال سحري بين مشهدين"), cell("تجديد مجلس قديم")],
    [cell("إنتاج متكامل", { bold: true }), cell("إعلان كامل بمراجع وتعديل ومونتاج"), cell("إعلان «قهوة الضحى» 30 ثانية")],
  ].map((r) => r.reverse()), { x: M, y: 1.7, w: W - 2 * M, colW: [2.6, 5.2, 4.333].reverse(), fontSize: 17, color: HEX.dk1, border: { type: "solid", pt: 1, color: "D5EBE1" }, fill: { color: HEX.lt2 }, rowH: 0.95, valign: "middle" });

  s = slide("CONTENT", S, "وصفة برومبت الفيديو", "في صورة ← فيديو، الصورة فيها الشكل. البرومبت يوصف الحركة بس: وش يصير، وكيف تتحرك الكاميرا.");
  await cards(s, [
    { icon: "FaUserCircle", title: "المشهد والشخصية", body: "من؟ ووين؟" },
    { icon: "FaRoute", title: "الحركة", body: "وش يصير؟ فعل واحد واضح" },
    { icon: "FaCamera", title: "حركة الكاميرا", body: "Dolly in · Orbit · Drone" },
    { icon: "FaSun", title: "الجو والإضاءة", body: "غروب ذهبي، ضباب، ليل" },
    { icon: "FaClock", title: "الإيقاع والمدة", body: "بطيء، سريع، 5 ثواني" },
    { icon: "FaMusic", title: "الصوت", body: "طقطقة البن، موج، عود" },
  ], { cols: 3, h: 5.0 });

  s = slide("CONTENT", S, "قاموس حركات الكاميرا", "اكتب اسم الحركة بالإنجليزي في البرومبت، النماذج تفهمها أحسن.");
  await cards(s, [
    { icon: "FaSearch", title: "Dolly in / out", body: "تقرّب أو تبعد بهدوء، للتركيز" },
    { icon: "FaCompass", title: "Orbit", body: "تدور حول الشخصية أو المنتج" },
    { icon: "FaExchangeAlt", title: "Pan", body: "تلف يمين ويسار، تكشف المكان" },
    { icon: "FaArrowLeft", title: "Tilt", body: "تطالع فوق أو تحت، تكشف الطول" },
    { icon: "FaRocket", title: "Drone / Aerial", body: "من الجو، افتتاحية مبهرة" },
    { icon: "FaRoute", title: "Tracking", body: "تلحق الشخصية وهي تمشي" },
    { icon: "FaMobileAlt", title: "Handheld", body: "كاميرا باليد، إحساس واقعي" },
    { icon: "FaLayerGroup", title: "Crane", body: "ترتفع لفوق، نهاية قوية" },
  ], { cols: 4, h: 5.0, iconD: 0.6, titleSize: 17, bodySize: 14 });

  s = slide("CONTENT", S, "شوف الحركة: Orbit في كورنيش مطرح", pn("V2"));
  await mediaBox(s, { x: 3.2, y: 1.55, w: 8.9, h: 5.0, id: "V2", label: "ضعي هنا فيديو حركة Orbit في كورنيش مطرح" });
  T(s, bullets(["Orbit", "غروب ذهبي", "8 ثواني"]), { x: M, y: 2.2, w: 2.3, h: 2.5, fontSize: 16, paraSpaceAfter: 12 });

  s = slide("CONTENT", S, "تطبيق: نحرّك «قهوة الضحى»", pn("V3", "V4", "V5", "V6"));
  const bw = (W - 2 * M - 0.3) / 2, bh = 2.35;
  const vids = [["V3", "مشهد 1 · فجر الجبل (Drone)"], ["V4", "مشهد 2 · تحميس البن (Handheld)"], ["V5", "مشهد 3 · صب القهوة (Dolly in)"], ["V6", "مشهد 4 · المنتج (Orbit)"]];
  for (let i = 0; i < 4; i++) {
    const r = Math.floor(i / 2), cc = i % 2;
    await mediaBox(s, { x: W - M - (cc + 1) * bw - cc * 0.3, y: 1.6 + r * (bh + 0.3), w: bw, h: bh, id: vids[i][0], label: vids[i][1], color: d.ACC[i] });
  }

  s = slide("CONTENT", S, "إطار ← إطار: تجديد المجلس", pn("I8", "I9", "V7"));
  const fw = 3.6, fh = 2.2;
  await mediaBox(s, { x: W - M - fw, y: 1.6, w: fw, h: fh, id: "I8", label: "قبل · المجلس القديم", kind: "image", color: C.accent2 });
  await mediaBox(s, { x: W - M - fw, y: 4.2, w: fw, h: fh, id: "I9", label: "بعد · المجلس الجديد", kind: "image", color: C.accent1 });
  await mediaBox(s, { x: M, y: 1.6, w: W - 2 * M - fw - 0.4, h: 4.8, id: "V7", label: "ضعي هنا فيديو الانتقال من قبل إلى بعد" });

  s = slide("CONTENT", S, "مشاكل شائعة وحلولها", "لا تيأس من أول محاولة. التوليد مثل صيد السمك: تحتاج صبر وأكثر من رمية.");
  s.addTable([
    [hdr("المشكلة"), hdr("الحل")],
    [cell("الوجه يتغيّر بين المشاهد", { bold: true }), cell("ثبّت الشخصية بورقة مرجعية، واستخدم صورة ← فيديو")],
    [cell("اليدين أو الأصابع مشوهة", { bold: true }), cell("قلّل حركة اليدين، أو اختر لقطة ما تبيّن اليد قريب")],
    [cell("النص العربي يطلع خربان", { bold: true }), cell("لا تولّده داخل الصورة. أضفه في Canva أو CapCut")],
    [cell("الحركة غريبة أو سريعة", { bold: true }), cell("فعل واحد في كل مشهد، واكتب «slow» و«smooth»")],
    [cell("الأداة ترفض الطلب", { bold: true }), cell("أعد صياغة الوصف بلطف، وتجنب الأسماء الحقيقية والعلامات التجارية")],
  ].map((r) => r.reverse()), { x: M, y: 1.6, w: W - 2 * M, colW: [4.4, 7.733].reverse(), fontSize: 17, color: HEX.dk1, border: { type: "solid", pt: 1, color: "D5EBE1" }, fill: { color: HEX.lt2 }, rowH: 0.8, valign: "middle" });

  s = slide("CONTENT", S, "فكّر كمخرج، مو بس صانع محتوى", "الأداة عند الكل. اللي يفرق هو ذوقك وقراراتك.");
  await cards(s, [
    { icon: "FaEye", title: "شوف قبل لا تولّد", body: "تخيّل اللقطة في راسك أول." },
    { icon: "FaCut", title: "كل لقطة لها سبب", body: "ليش هالزاوية؟ ليش هالحركة؟" },
    { icon: "FaHeart", title: "الإحساس أول", body: "الناس تتذكر الشعور، مو التقنية." },
    { icon: "FaExchangeAlt", title: "نوّع اللقطات", body: "واسعة ثم قريبة ثم تفاصيل." },
    { icon: "FaHeadphones", title: "الصوت نص الفيلم", body: "صوت ضعيف يخرب صورة حلوة." },
    { icon: "FaCheck", title: "اختر الأحسن بس", body: "ولّد كثير، وما تستخدم إلا الأفضل." },
  ], { cols: 3, h: 5.0 });

  // ---------- Section 2: audio ----------
  S = "الصوت";
  await section(S, 2, "الصوت", "تعليق صوتي عربي، حوار، دبلجة، وموسيقى", "FaMicrophone", 5);

  s = slide("CONTENT", S, "أدوات الصوت");
  await cards(s, [
    { icon: "FaMicrophone", title: "ElevenLabs", body: "تعليق صوتي عربي، مؤثرات، ودبلجة لأي لغة." },
    { icon: "FaUserTie", title: "HeyGen", body: "أفاتار يتكلم بصوتك أو بصوت مولّد." },
    { icon: "FaStar", title: "Omni 1.2 · Veo 3.1", body: "صوت وحوار داخل الفيديو نفسه." },
    { icon: "FaMusic", title: "ElevenLabs Music", body: "موسيقى خلفية وأناشيد حسب طلبك." },
  ], { cols: 4, h: 5.0, titleSize: 17 });

  s = slide("CONTENT", S, "أسرار الصوت العربي", "جربي مع المتدربين نفس الجملة مرة بدون تشكيل ومرة بتشكيل، وقارنوا النطق.");
  await cards(s, [
    { icon: "FaPen", title: "شكّل الكلمات الصعبة", body: "«الضُّحى» بدل «الضحى»" },
    { icon: "FaKeyboard", title: "الأرقام بالحروف", body: "«ثمانية عشر نوفمبر» بدل «18 نوفمبر»" },
    { icon: "FaPause", title: "علامات الترقيم نَفَس", body: "الفاصلة والنقاط «…» تعطي وقفات طبيعية" },
    { icon: "FaUserCircle", title: "اختر صوت يناسبك", body: "دافي للإعلان، رسمي للوثائقي" },
    { icon: "FaBook", title: "قاموس النطق", body: "أضف أسماء مثل «مطرح» و«سمائل»" },
    { icon: "FaRoute", title: "جرّب جملة قصيرة أول", body: "قبل ما تولّد النص كامل" },
  ], { cols: 3, h: 5.0 });

  s = slide("CONTENT", S, "التعليق الصوتي لـ «قهوة الضحى»", pn("A1", "M1"));
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: W - M - 7.2, y: 1.6, w: 7.2, h: 4.95, rectRadius: 0.15, fill: { color: C.text2 }, line: { color: C.text2 } });
  T(s, [
    { text: "في الجبل الأخضر… الصبح له ريحة ثانية.", options: { breakLine: true } },
    { text: "ريحة بن يتحمّس على مهل… وهيل… وحكاية جدّة.", options: { breakLine: true } },
    { text: "قهوة الضحى… من الجبل لفنجانك.", options: { breakLine: true } },
    { text: "ضيّف بقهوة تشبهنا.", options: { bold: true, color: C.accent3 } },
  ], { x: W - M - 6.8, y: 1.9, w: 6.4, h: 4.4, fontSize: 24, color: C.background1, paraSpaceAfter: 18, valign: "middle" });
  await mediaBox(s, { x: M, y: 1.6, w: W - 2 * M - 7.5, h: 2.35, id: "A1", label: "التعليق الصوتي", kind: "audio" });
  await mediaBox(s, { x: M, y: 4.2, w: W - 2 * M - 7.5, h: 2.35, id: "M1", label: "الموسيقى", kind: "audio", color: C.accent3 });

  s = slide("CONTENT", S, "حوار بين شخصيتين ودبلجة", pn("V8"));
  await mediaBox(s, { x: M, y: 1.6, w: 7.0, h: 4.95, id: "V8", label: "ضعي هنا فيديو الحوار: «حياك الله! تفضل، القهوة جاهزة»" });
  await cards(s, [
    { icon: "FaComments", title: "الحوار", body: "اكتب كل جملة بين علامتي تنصيص مع اسم المتكلم. لو النطق ما زبط، ولّد الصوت في ElevenLabs وركّبه." },
    { icon: "FaLanguage", title: "الدبلجة", body: "ارفع الفيديو في ElevenLabs واختر اللغة، ويحافظ على نبرة الصوت." },
  ], { cols: 1, x0: M + 7.3, w: W - 2 * M - 7.3, h: 4.95, titleSize: 18, bodySize: 14 });

  // ---------- Section 3: magic touch ----------
  S = "اللمسة السحرية";
  await section(S, 3, "اللمسة السحرية", "التعديل بالذكاء الاصطناعي ومونتاج CapCut", "FaMagic", 0);

  s = slide("CONTENT", S, "عدّل الفيديو بكلمة", pn("E1"));
  await cards(s, [
    { icon: "FaMagic", title: "Kling O1 Video Edit", body: "غيّر الملابس أو الخلفية أو الوقت بالأمر، بدون إعادة تصوير." },
    { icon: "FaUserAstronaut", title: "Kling Motion Control", body: "صوّر حركتك بالجوال، وانقلها لشخصيتك المولّدة." },
    { icon: "FaStar", title: "Omni 1.2 · تعديل وتمديد", body: "عدّل مقطع لين 15 ثانية، أو مدّده لين يكمل المشهد." },
  ], { cols: 3, h: 3.5, titleSize: 17, bodySize: 14 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.4, w: W - 2 * M, h: 1.0, rectRadius: 0.5, fill: { color: C.background2 }, line: { color: C.accent2, width: 2, dashType: "dash" } });
  T(s, [{ text: "E1 · جرّب: ", options: { bold: true, color: C.accent2 } }, { text: "«غيّر الدشداشة البيضاء لكحلي، وخلّ الوقت ليل مع أنوار الكورنيش»" }], { x: M + 0.4, y: 5.4, w: W - 2 * M - 0.8, h: 1.0, fontSize: 18, valign: "middle" });

  s = slide("CONTENT", S, "أساسيات CapCut في 6 خطوات", "خلي المتدربين يركّبون إعلان «قهوة الضحى» قدامك خطوة بخطوة.");
  await flow(s, [
    { title: "مشروع جديد", body: "9:16 للريلز\n16:9 لليوتيوب", color: C.accent1 },
    { title: "رتّب وقص", body: "اللقطات حسب السكربت، وشيل الزيادات", color: C.accent4 },
    { title: "انتقالات", body: "بسيطة وناعمة. لا تكثر منها", color: C.accent2 },
    { title: "صوت وموسيقى", body: "تعليق + موسيقى + مؤثرات صوتية", color: C.accent6 },
    { title: "نص وترجمة", body: "ترجمة تلقائية وشعار في الأخير", color: C.accent5 },
    { title: "تصدير", body: "1080p، 30 إطار", color: C.accent1 },
  ], { y: 2.1, h: 3.6, titleSize: 18, bodySize: 15 });

  // ---------- Section 4: applications ----------
  S = "تطبيقات ومشروعك";
  await section(S, 4, "تطبيقات ومشروعك", "وش تقدر تسوي بعد الورشة، ومشروع التخرج", "FaStore", 2);

  s = slide("CONTENT", S, "وش تقدر تسوي بعد الورشة؟");
  await cards(s, [
    { icon: "FaStore", title: "إعلان لمحلك", body: "مطعم، عطور، حلوى، أو متجر إلكتروني" },
    { icon: "FaFilm", title: "وثائقي قصير", body: "قصة قلعة بهلا أو تاريخ سوق مطرح" },
    { icon: "FaPodcast", title: "بودكاست وكتاب صوتي", body: "بصوت مولّد واحترافي" },
    { icon: "FaBirthdayCake", title: "أناشيد المناسبات", body: "أعياد الميلاد، المواليد، والأعراس" },
    { icon: "FaFlag", title: "تهاني المناسبات", body: "اليوم الوطني، العيد، ورمضان" },
    { icon: "FaYoutube", title: "قناة محتوى", body: "ملخصات وقصص على يوتيوب وتيك توك" },
  ], { cols: 3, h: 5.0 });

  s = slide("CONTENT", S, "مشروع التخرج: إعلانك الأول", "كل متدرب يعرض إعلانه في آخر الورشة، ونصوّت على أفضل فكرة عمانية.");
  await cards(s, [
    { icon: "FaLightbulb", title: "فكرة عمانية", body: "من بنك الأفكار أو مشروعك" },
    { icon: "FaPen", title: "سكربت", body: "4 إلى 6 مشاهد" },
    { icon: "FaUserCircle", title: "شخصية ثابتة", body: "ورقة مرجعية واحدة" },
    { icon: "FaVideo", title: "فيديو", body: "15 إلى 30 ثانية" },
    { icon: "FaMicrophone", title: "صوت", body: "تعليق صوتي + موسيقى" },
    { icon: "FaCut", title: "مونتاج", body: "شعار ودعوة في النهاية" },
  ], { cols: 3, h: 3.4, iconD: 0.6, titleSize: 17, bodySize: 14 });
  await mediaBox(s, { x: M, y: 5.25, w: W - 2 * M, h: 1.2, id: "إعلان «قهوة الضحى» كامل", label: "ضعي هنا الإعلان النهائي بعد المونتاج كمثال" });

  s = slide("CONTENT", S, "خطتك لـ 5 أيام بعد الورشة", "ساعة يوميًا تكفي. المهم الاستمرار.");
  await flow(s, [
    { title: "اليوم 1", body: "سجّل في الأدوات، وتعرّف على واجهاتها، وتغذية بصرية في Pinterest", color: C.accent1 },
    { title: "اليوم 2", body: "اكتب السكربت، وولّد الصوت وصور المشاهد", color: C.accent4 },
    { title: "اليوم 3", body: "اختر أحسن الصور، وكمّل الناقص، وجهّز برومبتات الفيديو", color: C.accent2 },
    { title: "اليوم 4", body: "حرّك المشاهد، وولّد أكثر من نسخة، واختر الأفضل", color: C.accent6 },
    { title: "اليوم 5", body: "مونتاج في CapCut، ونشر، ومشاركة مع المجموعة", color: C.accent5 },
  ], { y: 2.1, h: 4.1, titleSize: 20, bodySize: 15 });

  await closing(d, "يلا نبدع!", ["عندك الحين السستم كامل", "من الفكرة إلى الإعلان", "ابدأ بفكرة بسيطة من حياتك", "شاركنا إعلانك الأول", "شكرًا لكم"], "FaHeart");

  await d.save("/home/user/Zayana-/workshop/ورشة-زيانه-اليوم-الثاني.pptx");
  console.log("day2 ok");
})().catch((e) => { console.error(e); process.exit(1); });
