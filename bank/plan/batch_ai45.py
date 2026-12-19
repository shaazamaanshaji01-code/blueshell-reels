# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld226', 'nri_family', 'A', 'veranda', 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ ബോട്ട് പ്ലാൻ', [('A', 'wide', 'ബാലാ, ഗൾഫിൽ നിന്ന് അവധിക്ക് വരുമ്പോൾ ബോട്ട് യാത്ര എങ്ങനെ പ്ലാൻ ചെയ്യും?'), ('V', 'V', 'ശാന്തേ, ആദ്യം തന്നെ എയർപോർട്ട് എത്തുമ്പോൾ ഉള്ള സമയം കണക്കാക്കണം.'), ('A', 'A', 'യാത്രയ്ക്ക് മുൻപ് ഒരു രാത്രി സ്റ്റേ വേണോ?'), ('V', 'wide', 'അത് ഓരോരുത്തരുടെയും സൗകര്യം പോലെ തീരുമാനിക്കാം.'), ('V', 'V', 'ബെഡ്\u200cറൂമുകളുടെ എണ്ണവും ഗസ്റ്റ് ലിമിറ്റും ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'wide', 'ഞാൻ വരും മുൻപ് എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങിറിക്കാം.')],
 'ഗൾഫിൽ നിന്ന് വരുമ്പോൾ\nവിവരങ്ങൾ ചോദിക്കുക', topics.CTAS['plan'][0], theme='new',
 cap_ml='ഗൾഫിൽ നിന്ന് വരുമ്പോൾ യാത്രയുടെ ഓരോ ഘട്ടവും കൃത്യമായി പ്ലാൻ ചെയ്യുക. ബോട്ട് യാത്രയ്ക്കുള്ള റൂട്ടും റൂം വിവരങ്ങളും മുൻകൂട്ടി ചോദിച്ചറിയണം. ഈ വിവരം ഗൾഫിലുള്ള നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a backwater trip during your Gulf vacation? Plan your arrival and stay ahead. Get all bedroom and guest limits in writing. Send this to a friend who is planning a trip from the Gulf.',
 cap_mg='Gulf-il ninnu varumbol houseboat plan engane? Plan your arrival and stay in advance. Send this video to your friend in the Gulf who is planning a Kerala trip.')
