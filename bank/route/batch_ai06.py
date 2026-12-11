# route: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd023', 'lake_vs_canal', 'A', 'houseboat', 'വെമ്പനാട് കായൽ കാണാൻ\nആഗ്രഹിക്കുന്നവർ അറിയേണ്ടത്', [('A', 'wide', 'ബൈജൂ, വലിയ കായലാണോ ചെറിയ തോടുകളാണോ ബോട്ട് പോകുക?'), ('V', 'V', 'ലക്ഷ്മീ, അത് നമ്മൾ ചോദിക്കുന്നതിനനുസരിച്ച് മാറുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും പോകുന്ന വഴി വ്യത്യസ്തമാണ്.'), ('V', 'wide', 'ആദ്യമേ വാട്സ്ആപ്പിൽ റൂട്ട് വിവരങ്ങൾ ചോദിച്ച് വാങ്ങുക.')],
 'കായൽ യാത്ര ആഗ്രഹിക്കുന്ന\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='വലിയ വെമ്പനാട് കായൽ കാണണമോ ചെറിയ തോടുകളിലൂടെ പോകണമോ എന്നത് ബോട്ടിന്റെ വലിപ്പവും റൂട്ടും അനുസരിച്ചിരിക്കും. ഏതെല്ലാം ഭാഗങ്ങളാണ് യാത്രയിൽ ഉൾപ്പെടുന്നത് എന്ന് മുൻകൂട്ടി അറിയുന്നത് നല്ലതാണ്. ഈ വിവരം അറിയേണ്ട നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Whether your trip covers the large Vembanad lake or narrow canals depends on the boat size and route. It is always wise to confirm the route details on WhatsApp beforehand. Send this to a friend planning a trip.',
 cap_mg='Valiya Vembanad kaayal aano cheriya thodukalaano coverage ennathu boat type anusarichirikkum. Route details munkootti WhatsAppil chodichu manassilaakkuka. Ee info venda koottukaarkku ithu ayachu kodukkoo.')

duo('rtd024', 'photo_route', 'A', 'canal', 'ഫോട്ടോ എടുക്കാൻ നല്ല\nസ്ഥലം എവിടെയാണെന്ന് അറിയാമോ?', [('A', 'wide', 'സുനിലേ, നല്ല ഭംഗിയുള്ള വഴിയിലൂടെ പോയാൽ കൊള്ളാമായിരുന്നു.'), ('V', 'V', 'പ്രിയേ, അത് ഏത് ബോട്ടിലാണ് കിട്ടുക?'), ('A', 'A', 'പോകേണ്ട സ്ഥലങ്ങളും വഴികളും മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'ഏതെല്ലാം ഭാഗങ്ങൾ കവർ ചെയ്യുമെന്ന് എഴുതി വാങ്ങണം.')],
 'പോകുന്ന വഴികൾ\nകൃത്യമായി ചോദിക്കുക', topics.CTAS['route'][0], theme='new',
 cap_ml='മനോഹരമായ കാഴ്ചകളും ഫോട്ടോ സ്പോട്ടുകളും കാണാൻ ഏത് വഴിയാണ് ബോട്ട് പോകുന്നതെന്ന് അറിയണം. പ്രധാന കായലാണോ ഉൾനാടൻ വഴികളാണോ എന്ന് ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കാം. വിവരങ്ങൾ വാട്സ്ആപ്പിൽ വാങ്ങുന്നത് സഹായകരമാകും. നിങ്ങൾ ഏത് റൂട്ടാണ് കൂടുതൽ ഇഷ്ടപ്പെടുന്നത്?',
 cap_en='To enjoy scenic views and photo spots, check which areas the boat will cover. Ask if the trip goes through the main lake or small waterways. Getting details in writing via WhatsApp is recommended. Which route do you prefer?',
 cap_mg='Nalla kaazhchakal kaanaan boat ethu vazhiyaanu pokunnathu ennariyanam. Main lake aano thodukalaano ennathu munkootti chodikkaam. Details WhatsAppil vaangunnathaannu nallathu. Ningalkku ethu route aanu ishtam?')

duo('rtd025', 'village_life', 'A', 'ferry', 'വള്ളംകളി ദിവസങ്ങളിൽ\nറൂട്ട് മാറുമോ?', [('A', 'wide', 'ടോണീ, വള്ളംകളിയുള്ള ദിവസം ട്രിപ്പ് പോയാൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'മീരേ, സാധാരണ പോകുന്ന വഴിയിലൂടെ പോകാൻ പറ്റുമോ?'), ('A', 'A', 'സർക്കാരിന്റെ നിയമങ്ങളും ദിവസവും അനുസരിച്ച് വഴി മാറും.'), ('V', 'wide', 'ബോട്ട് റേസ് ദിവസങ്ങളിൽ റൂട്ട് മാറ്റം ഉണ്ടാകുമോ എന്ന് ചോദിക്കണം.')],
 'പ്രത്യേക ദിവസങ്ങളിലെ\nറൂട്ട് അറിയുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='ട്രോഫി വള്ളംകളി ദിവസങ്ങളിലും മഴക്കാലത്തും വാട്ടർ ലെവലും സർക്കാർ നിയന്ത്രണങ്ങളും അനുസരിച്ച് ബോട്ട് റൂട്ടുകളിൽ മാറ്റമുണ്ടാകാം. അത്തരം ദിവസങ്ങളിൽ ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ വഴി ചോദിച്ച് ഉറപ്പാക്കുക. വള്ളംകളി കാണാൻ ആലപ്പുഴയിൽ പോയിട്ടുണ്ടോ?',
 cap_en='Boat race days or monsoon seasons can bring route changes due to water levels and government regulations. Always check the specific route options for such days before booking. Have you ever visited Alappuzha during a boat race?',
 cap_mg='Vallamkali divasangalilum mazhakkalathum route maaraam. Water levelum rulesum anusarichu maattam varaam. Trippin munbu exact route WhatsAppil chodichu urappaakkuka. Ningal vallamkali kaanaan poyittoondoo?')

duo('rtt027', 'first_timer_route', 'B', 'veranda', '3 കാര്യം:\nറൂട്ട് ഉറപ്പാക്കാൻ', [('A', 'wide', 'ബാലാ, ആലപ്പുഴ ട്രിപ്പിൽ റൂട്ട് എങ്ങനെ കൃത്യമാക്കാം?'), ('V', 'V', 'ശാന്തേ, നമ്മൾ എന്തൊക്കെയാണ് പ്രധാനമായും ചോദിക്കേണ്ടത്?'), ('A', 'A', 'പ്രധാന കായലാണോ ചെറിയ തോടാണോ എന്ന് വ്യക്തമാക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സ്ആപ്പിൽ മെസ്സേജായി വാങ്ങണം.')],
 'വാട്സ്ആപ്പിൽ മെസ്സേജ്\nവാങ്ങി വെയ്ക്കുക', topics.CTAS['route'][0], theme='tip',
 cap_ml='ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ റൂട്ട് കാര്യങ്ങളിൽ 3 കാര്യങ്ങൾ ഓർക്കുക: കായലാണോ തോടാണോ എന്ന് ചോദിക്കുക, രാത്രി എവിടെ നിർത്തുമെന്ന് അറിയുക, ഇവയെല്ലാം വാട്സ്ആപ്പിൽ മെസ്സേജായി വാങ്ങുക. യാത്രയ്ക്ക് മുൻപ് റൂട്ട് ചോദിക്കാറുണ്ടോ?',
 cap_en='3 things to keep in mind regarding routes: ask if it covers main lake or canals, find out where it halts for the night, and get all details confirmed on WhatsApp. Do you usually ask for route details before your trip?',
 cap_mg='Alappuzha trip plan cheyyumbol 3 kaaryam orkkuka: lake aano canal aano ennariyuka, night halt sthalam chodikkuka, details WhatsAppil vaanguka. Yathrakku munbu ningal route chodikkarundo?')

