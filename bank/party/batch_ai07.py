# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd032', 'birthday', 'A', 'houseboat', 'ബോട്ടിൽ ബർത്ത്ഡേ പ്ലാൻ,\nഡെക്കറേഷൻ ആര് ചെയ്യും?', [('A', 'wide', 'ബൈജൂ, ആഘോഷങ്ങൾ ബോട്ടിൽ ചെയ്യാൻ പ്ലാൻ ഉണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, എന്തൊക്കെ ക്രമീകരണം തരുമെന്ന് ചോദിച്ചോ?'), ('A', 'A', 'ഓരോ ബോട്ട് അനുസരിച്ച് ഇത് മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പ് വരുത്തൂ.')],
 'ആഘോഷം പൊളിക്കാൻ\nചോദ്യം ചെയ്യൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='ബോട്ടിൽ പിറന്നാൾ ആഘോഷിക്കുമ്പോൾ എന്തൊക്കെ ലഭിക്കുമെന്ന് മുൻകൂട്ടി ചോദിക്കണം. ഓരോ ബോട്ടിന്റെയും രീതികൾ വ്യത്യാസപ്പെടും. വാട്സാപ്പിൽ ചോദിച്ച് ഇത് ഉറപ്പാക്കുന്നത് എങ്ങനെയുണ്ട്?',
 cap_en='When planning a birthday on a boat, ask what arrangements are provided. Rules vary by boat. Have you checked this on WhatsApp yet?',
 cap_mg='Bottil birthday aagoshikkumbol enthengilum arrangements kittumo ennu chodikkanam. Oru boatile pole alla mattethu. WhatsAppil chodicho?')

duo('ptd033', 'anniversary', 'A', 'veranda', 'ആനിവേഴ്സറി കേക്ക്,\nബോട്ടിൽ ഫ്രിഡ്ജ് ഉണ്ടോ?', [('A', 'wide', 'ബാലാ, കേക്ക് എവിടെ സൂക്ഷിക്കുമെന്ന് നോക്കിയോ?'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടിലും ഇത് കിട്ടണമെന്നില്ല.'), ('A', 'A', 'കൊണ്ടുവരുന്ന സാധനങ്ങൾ മുൻകൂട്ടി പറയുക.'), ('V', 'wide', 'ചെറിയ കാര്യങ്ങൾ പോലും ശ്രദ്ധിക്കുക.')],
 'ആനിവേഴ്സറി യാത്ര\nമനോഹരമാക്കാൻ', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി കേക്ക് സൂക്ഷിക്കാൻ ആവശ്യമായ സൗകര്യങ്ങൾ ബോട്ടിൽ ഉണ്ടോ എന്ന് ചോദിക്കുക. ഇത് ഓരോ ബോട്ട് അനുസരിച്ച് മാറും. വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Ask if there are facilities to store the anniversary cake on the boat. This varies by boat. Check details on WhatsApp.',
 cap_mg='Anniversary cake sookshikkan ulla facilities undo ennu chodikkanam. Ithokke boat anusarichu maarum. WhatsAppil chodichu manassilakku.')

duo('ptd034', 'proposal', 'A', 'sunset', 'പ്രൊപ്പോസൽ പ്ലാൻ ചെയ്യുമ്പോൾ\nടൈമിംഗ് തെറ്റിയാൽ?', [('A', 'wide', 'ലിജോ, സർപ്രൈസ് സമയം കൃത്യമായി നോക്കണ്ടേ?'), ('V', 'V', 'രശ്മീ, ടൈമിംഗ് ഒരോ ദിവസവും മാറാറുണ്ട്.'), ('A', 'A', 'ആളുകളുടെ എണ്ണവും സമയവും പ്രധാനമാണ്.'), ('V', 'wide', 'കൃത്യമായി ചോദിച്ച് എഴുതി വാങ്ങൂ.')],
 'മനോഹരമായ നിമിഷങ്ങൾ\nതയ്യാറെടുക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='പ്രൊപ്പോസ് ചെയ്യാൻ പ്ലാൻ ചെയ്യുമ്പോൾ സമയവും ക്രമീകരണങ്ങളും മുൻകൂട്ടി ചോദിച്ചറിയണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങ്. ഈ യാത്രയിൽ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?',
 cap_en='When planning a proposal, ask about timing and arrangements in advance. Get it in writing on WhatsApp. What are your plans?',
 cap_mg='Propose cheyyan plan cheyyumbol samayavum arrangementsum munkooti chodichariyanam. WhatsAppil ezhuthi vaangoo.')

duo('ptt035', 'reunion', 'B', 'houseboat', '3 കാര്യം:\nകൂട്ടുകാരു ഒത്തുകൂടൽ', [('A', 'wide', 'ബൈജൂ, ആളുകൾ കൂടുമ്പോൾ അംഗങ്ങൾ എത്രയാകാം?'), ('V', 'V', 'ലക്ഷ്മീ, ഗസ്റ്റ് ലിമിറ്റ് ഓരോ ബോട്ടിനും വ്യത്യാസമാണ്.'), ('A', 'A', 'എത്ര പേർക്ക് കയറാമെന്ന് ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ കണക്ക് ഉറപ്പിക്കുക.')],
 'കൂട്ടുകാരുമായി യാത്ര\nവിജയകരമാക്കാൻ', topics.CTAS['party'][0], theme='tip',
 cap_ml='കൂട്ടുകാർ ഒത്തുകൂടുമ്പോൾ അംഗങ്ങളുടെ എണ്ണം വളരെ പ്രധാനമാണ്. ഓരോ ബോട്ടിനും അതിന്റേതായ പരിധികളുണ്ട്. വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='Guest count is crucial when friends gather. Each boat has its limits. Check the details on WhatsApp.',
 cap_mg='Koottukar othukoodumbol aalukalude ennam mukhya aanu. Oru boatilum limit vyathyasamanu. WhatsAppil chodichu manassilakku.')

duo('ptd037', 'reunion', 'B', 'homestay', 'വലിയ കൂട്ടം വരുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെ?', [('A', 'wide', 'ജോമോനേ, ബോട്ടിൽ കയറുമ്പോൾ തിരക്കാണോ?'), ('V', 'V', 'ടീനേ, അംഗങ്ങളുടെ എണ്ണം മുൻകൂട്ടി പറയണം.'), ('A', 'A', 'റൂം കൗണ്ടും മറ്റ് സൗകര്യങ്ങളും മാറും.'), ('V', 'wide', 'എല്ലാം കൃത്യമായി ചോദിച്ചുറപ്പിക്കൂ.')],
 'ഈ വീഡിയോ കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='വലിയ സംഘമായി ബോട്ടിൽ കയറുമ്പോൾ ശ്രദ്ധിക്കേണ്ട ചില കാര്യങ്ങളുണ്ട്. ഈ വീഡിയോ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='There are things to keep in mind when a large group boards a boat. Send this video to your friend.',
 cap_mg='Valiya sangamayi bottil kayarumbol sradhikkenda karyangal undo? Indengil ee video koottukaranu ayachu kodukkoo.')

