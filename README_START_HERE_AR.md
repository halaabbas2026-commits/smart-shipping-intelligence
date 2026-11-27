# التشغيل شبه التلقائي على اللابتوب (خيار Docker-only)

**لا يمكن تشغيل البرنامج على لابتوبك عن بُعد من هذه المحادثة.** لتقليل الخطوات جهزنا `RUN_SETUP.cmd`.

1. فكّي ضغط الحزمة كاملة داخل مجلد واحد على Windows.
2. تأكدي أن Docker Desktop شغّال، ثم افتحي `RUN_SETUP.cmd` بالنقر المزدوج، واسمحي لعملية تنزيل صورة Ollama والنموذج (قرابة 2 GB للنموذج؛ يحتاج مساحة وذاكرة).
3. ينتج عن السكربت: شبكة Docker اسمها `shipping_local`، وحاوية جديدة `shipping-ollama` (مع Volume جديد لحفظ النموذج)، وربط الشبكة بحاوية `n8n` الموجودة **بدون حذفها**، وتنزيل `qwen2.5:3b`، ومحاولة استيراد ملفي Workflow. لا يغيّر إعدادات OpenAI ولا ينشئ حساباً مدفوعاً.
4. افتحي n8n وابحثي عن `01 - Shipping AI Agent (Ollama + Read-only Data Tools)`، ثم افتحي Node `Ollama Chat Model` وأنشئي Credential بعنوان `http://shipping-ollama:11434`، مع ترك API Key فارغاً. اختاري `qwen2.5:3b`، واحفظي الـWorkflow، ثم اختبريه من **Open Chat**.
5. Workflow الثاني المستورد يستخدم Ollama REST مباشرة عبر الشبكة نفسها **بدون Credential**. شغليه من Execute Workflow لاختبار 5 شكاوى.

**حدود هذه الطريقة:** أمر واحد يثبت الشبكة والنموذج ويستورد Workflows إذا سمحت نسخة n8n. *لكن يلزم منكِ تشغيل الملف، والسماح بالتنزيل، وحفظ Credential في واجهة n8n.* لن ينشأ ملف Power BI بصيغة PBIX تلقائياً؛ Excel وDAX والتصميم ضمن الحزمة.

**السلامة:** افحصي محتوى `RUN_SETUP.cmd` قبل تشغيله. السكربت لا يحذف الحاويات ولا يفتح منفذ Ollama على الإنترنت. يحتاج وصولاً إلى Docker Desktop وسحب صورة Ollama من الإنترنت. الملفات `SETUP_IMPORTED_*.flag` تمنع الاستيراد المكرر عند إعادة تشغيل نفس النسخة من المجلد. إذا أعدتِ تنزيل الحزمة في مجلد آخر، راجعي الاستيراد السابق قبل التشغيل لتجنّب نسخ مكررة.

---

# Shipping AI Agent — Project Delivery
## مشروع Shipping Operations & Customer Complaint Management

**Academic demo | 14 November 2026 | n8n + Ollama (Local) + Power BI**

> **تنبيه مهم:** كل بيانات الشحن داخل المشروع **تجريبية مصطنعة** (120 feedback records). لا تمثل شركة شحن حقيقية، ولا تمثل Olist. التصنيفات الموجودة في عمود `Reference_Category` هي **Rule-based baseline labels** وليست نتائج تم تشغيلها بواسطة AI. لا تُقدّمي النتائج المرجعية على أنها نتائج Ollama.

## 1) ماذا يحتوي المشروع؟

| الملف | الوظيفة |
| --- | --- |
| `01_n8n_Shipping_AI_Agent.json` | Workflow محادثة AI Agent حقيقي باستخدام **Ollama Chat Model + Conversation Memory + 2 JavaScript Tools** (البيانات والسياسات) |
| `02_n8n_Complaint_Classifier_DEMO.json` | Workflow تجريبي لتشغيل تصنيف **خمسة تعليقات فعلية من العينة** بواسطة Ollama API المحلي، وإرجاع النتائج المنظمة |
| `Shipping_PowerBI_Data.xlsx` | ملف Excel مجهز: `Shipping_Data`, `Dashboard_Summary`, `AI_Results`, `START_HERE` |
| `Shipping_Data.csv` | بيانات التجربة بصيغة CSV لـPower BI أو Excel |
| `PowerBI_Measures.dax` | مؤشرات DAX للمشروع |
| `Shipping_PowerBI_Theme.json` | ألوان وتنسيق مقترح لـ Power BI |
| `Shipping_Demo_Dashboard.html` | Dashboard تفاعلية Offline تفتح مباشرة بالمتصفح لعرض تصميم وتوزيعات الشكاوى |
| `Check_Local_Setup.ps1` | فحص **غير مدمّر** لاتصال Docker وOllama في Windows |

> **حدود التسليم:** لا يمكن لهذه المحادثة التحكم بلابتوبك أو تثبيت البرامج عليه. ملفات n8n صالحة للـImport ومهيأة للاختبار لكن لم يتم تشغيلها على جهازك هنا. الـPower BI مقدم كمصدر Excel مع DAX وTheme وليس ملف `.pbix` جاهزاً. صفحة HTML مستقلة وليست Power BI Report.

## 2) المتطلبات على لابتوب Windows

- Docker Desktop و n8n شغّالان (نفس الحاوية الحالية `n8n`، لا تحذفيها).
- Ollama لــWindows من https://ollama.com/download/windows
- تنزيل النموذج مرة واحدة، يحتاج تقريباً **1.9 GB** للتحميل وذاكرة إضافية للتشغيل:

```powershell
ollama --version
ollama pull qwen2.5:3b
ollama run qwen2.5:3b
```

جربي: `Classify: My parcel arrived 6 days late.`، وللخروج اكتبي `/bye`.

اختبار API الخاص بـOllama:

```powershell
Invoke-RestMethod -Uri "http://localhost:11434/api/tags"
```

تحققي من منفذ n8n؛ في جلساتك السابقة كان `32768` لكنه قد يتغير:

```powershell
docker ps --filter name=n8n
docker port n8n
```

## 3) استيراد AI Agent في n8n

1. افتحي رابط n8n الحالي (مثال: `http://localhost:32768`).
2. اضغطي **Create Workflow** ثم قائمة النقاط الثلاث **⋯ → Import from File** (قد يتغير مكان القائمة حسب إصدار n8n).
3. اختاري `01_n8n_Shipping_AI_Agent.json`.
4. افتحي عقدة `Ollama Chat Model`، ثم **Credential → Create New**.
5. اجعلي **Base URL** = `http://host.docker.internal:11434` (هذا عنوان Windows host من حاوية n8n على Docker Desktop).
6. Save ثم اختاري `qwen2.5:3b`. **لا تحتاج OpenAI API Key.**
7. تأكدي من التوصيلات: Chat Trigger → AI Agent، وChat Model + Memory + Data Lookup + Policy Lookup متصلة بأسفل الـAgent.
8. **Open Chat** وجربي الأسئلة التالية.

### Example prompts
- `How many high priority complaints are in the dataset?`
- `Show details of feedback FB-004 and suggest the next step.`
- `What are the top complaint categories and management recommendations?`
- `Classify this NEW complaint: My parcel was delivered to the wrong address.`
- `اعرض الشكاوى العاجلة وأهم المشاكل في الشحن.`

**توضيح عملي:** Data Lookup عبارة عن Tool يحتوي على نسخة ثابتة مضمنة من 120 سجلًا، ليست Live اتصالاً بExcel. إذا عدلتِ Excel بعد الاستيراد، لن يتحدث Tool تلقائياً. النظام للقراءة فقط، ولا يحفظ رسالة الشكوى الجديدة.

## 4) Workflow تصنيف جديد للتجربة

استوردي `02_n8n_Complaint_Classifier_DEMO.json`.

- لا يحتاج Credential لأنه يستخدم HTTP إلى `http://host.docker.internal:11434/api/chat` محلياً.
- افتحيه واضغطي **Execute Workflow**.
- `Load 5 Demo Complaints` يتضمن 5 تقييمات حقيقية **من بياناتنا التجريبية**: FB-004 وFB-005 وFB-006 وFB-014 وFB-002.
- `Ollama - Classify Complaint` يرسل كل تعليق للنموذج.
- `Validate and Format AI Output` يرجع أعمدة:
  `FeedbackID, OrderID, ReviewText, AI_Category, AI_Sentiment, AI_Priority, AI_Recommendation, AI_Evidence, AI_ProcessedAt, Model, ReviewStatus`.
- راجعي النتائج بشرياً. إذا ظهر `PARSE_REVIEW_REQUIRED` فهو يعني أن النموذج لم يُعطِ JSON قابلاً للاستخدام.
- لن تُرسل البيانات إلى خدمة OpenAI مدفوعة؛ الطلب محلي إلى Ollama.
- **لا يوجد حفظ تلقائي في Power BI أو Excel في هذا النموذج.** انسخي النتائج التي راجعتيها إلى صفحة `AI_Results` في Excel عندما تريدين مقارنتها.

يمكنك تغيير محتوى `Load 5 Demo Complaints` إلى أي تعليقات أخرى. ابدئي بــ2–5 فقط لأن تنفيذ عدة تصنيفات على CPU قد يكون بطيئاً.

## 5) إذا لم يتصل Docker بـOllama

- تحققي أولاً من نجاح أمر `Invoke-RestMethod` أعلاه.
- العنوان `localhost:11434` داخل n8n لا يشير إلى Windows؛ **استخدمي** `host.docker.internal:11434`.
- إذا تعذر الاتصال رغم أن Ollama يعمل على Windows، ممكن يكون Ollama لا يقبل الاتصال من عنوان Docker. **لا تغيّري Firewall ولا تفتحي المنفذ للإنترنت عشوائياً.**
- بديل محلي أكثر عزلاً: شغّلي Ollama كحاوية في Docker على شبكة خاصة مع n8n. هذه أوامر اختيارية ولا تحذف n8n:

```powershell
docker network create shipping_local
docker network connect shipping_local n8n
docker run -d --name shipping-ollama --network shipping_local -v shipping_ollama_data:/root/.ollama ollama/ollama
docker exec shipping-ollama ollama pull qwen2.5:3b
```

في هذه الحالة غيّري **Base URL في عقدة Chat Model** إلى:
`http://shipping-ollama:11434`

وغيّري **URL في عقدة HTTP Request** داخل Workflow الثاني إلى:
`http://shipping-ollama:11434/api/chat`

> إذا ظهرت رسالة `network already exists` أو `already connected` فلا تنشئي الشبكة مرة ثانية. هذا الخيار قد يحتاج ذاكرة كافية داخل Docker.

## 6) بناء Power BI Report

1. افتحي **Power BI Desktop → Get Data → Excel Workbook**.
2. اختاري `Shipping_PowerBI_Data.xlsx` ثم جدول **ShippingData** في Power Query.
3. تحققي من Data Types: `OrderDate`, `EstimatedDeliveryDate`, `ActualDeliveryDate` = Date؛ `FreightValue_BRL` = Decimal؛ `ReviewScore` و`DelayDays` = Whole Number.
4. من **Modeling → New Measure** انسخي **كل Measure وحده** من `PowerBI_Measures.dax`.
5. **View → Themes → Browse for themes** واختاري `Shipping_PowerBI_Theme.json`.

### صفحات التقرير المقترحة

**Page 1 — Operations Overview**
- KPI Cards: Total Feedback, Total Complaints, Complaint Rate %, High Priority Complaints, Average Review Score.
- Bar chart: Axis = `Reference_Category`, Values = Total Feedback.
- Donut chart: Legend = `Reference_Priority`, Values = Total Feedback.
- Trend: Axis = `Order Month`, Values = Total Feedback.
- Slicers: OrderDate, CustomerRegion, OrderStatus.

**Page 2 — Complaint Analytics**
- Bar chart: Complaints by CustomerRegion.
- Table: FeedbackID, OrderID, ReviewText, Reference_Category, Reference_Priority, DelayDays, Reference_Recommendation.
- KPI: Delayed Deliveries, Delivery Delay Rate %, Average Delay Days.
- Slicers: Reference_Category, Reference_Priority, ReviewScore.

**Page 3 — AI Recommendations & Quality**
- Table comparing manually reviewed `AI_Results` with `Shipping_Data` via FeedbackID.
- Create one-to-many or one-to-one relationship as applicable, **only after AI_Results has unique FeedbackIDs**.
- Compare AI_Category with Reference_Category and human review; investigate mismatches.
- Explain decision support, uncertainty and human approval.
- Note: no AI model results exist until you run Workflow 02 and enter/ingest outputs.

### Visual summary (current demo baseline)
- Total feedback: 120
- Complaints (reference label): 97
- High priority (reference label): 55
- Mean score: ~2.21 / 5

## 7) Academic framing (report / presentation)

**Business Problem:** Shipping service teams cannot manually triage high volumes of customer complaints consistently and rapidly.

**Objective:** Build a local AI Agent to retrieve operational complaint records, classify new feedback, propose next-step recommendations, and support Business Intelligence visualizations.

**System Components:**
- Dataset — synthetic feedback and order delivery fields
- BI Layer — Power BI KPIs and dashboards
- Agent Layer — n8n AI Agent
- LLM Layer — Ollama `qwen2.5:3b`, local inference
- Tools — Shipping Data Lookup + Shipping Policy Lookup
- Human Oversight — all recommendations pending review; no automated refunds/claims

**Methodology:** 120 simulated cases, rule-based reference labeling, five-record AI inference demonstration, qualitative evaluation of AI category/priority/policy output, dashboard interpretation.

**Limitations:**
- Simulated data: not generalizable to actual carrier performance.
- Reference labels are rule-based, not independently human-verified ground truth.
- Agent's dataset is a fixed embedded snapshot, not live synchronization.
- A local 3B model may classify imperfectly and sometimes fail to call tools.
- No automatic sending of notifications, changing order status, refunding, or saving newly classified cases.

**Next phase (optional):** Integrate Google Sheets / n8n Data Tables with controlled write permissions and a human approval step so reviewed AI results flow into Power BI automatically.

## Official references
- n8n AI Agent: https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent/
- n8n Ollama Chat Model: https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatollama/
- Ollama for Windows: https://ollama.com/download/windows
- Ollama Qwen2.5 3B: https://ollama.com/library/qwen2.5:3b
