# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd236', 'anniversary', 'A', 'sunset', 'ആനിവേഴ്സറി സർപ്രൈസ് ടൈമിംഗ്?', [('A', 'wide', 'ലിജോ, ആനിവേഴ്സറിക്ക് സൺസെറ്റ് സമയത്ത് സർപ്രൈസ് പ്ലാൻ ചെയ്യാമോ?'), ('V', 'V', 'രശ്മീ, തീർച്ചയായും, അതിനുള്ള ക്രമീകരണങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കാം.'), ('A', 'A', 'സമയം തെറ്റിയാൽ പ്രശ്നമാകുമോ?'), ('V', 'wide', 'ടൈമിംഗ് വളരെ പ്രധാനമാണ്, ബോട്ട് യാത്ര അനുസരിച്ച് മാറും.'), ('V', 'V', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ തന്നെ അവർക്ക് മെസ്സേജ് അയക്കാം.')],
 'കൃത്യമായ ടൈമിംഗ്\nഉറപ്പാക്കുക', topics.CTAS['party'][0], theme='crm',
 cap_ml='ആനിവേഴ്സറി സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ ടൈമിംഗ് എത്രത്തോളം പ്രധാനം? എല്ലാം കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വീഡിയോ ആർക്കാണ് ആവശ്യമുളത്?',
 cap_en='Planning an anniversary surprise during sunset? Timing matters a lot. Get all details in writing. Send this to your partner.',
 cap_mg='Anniversary surprise plan cheyyumbol timing evide nokkanam? Details sabhamayittu chodhichu vaanguka. Send this to someone planning a trip.')

duo('ptd240', 'anniversary', 'B', 'houseboat', 'ആനിവേഴ്സറിക്ക് സ്പെഷ്യൽ ഫുഡ് കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, ആനിവേഴ്സറി യാത്രയിൽ സ്പെഷ്യൽ ഭക്ഷണങ്ങൾ ലഭിക്കുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, മെനുവിനെക്കുറിച്ച് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കാൻ സാധിക്കും.'), ('A', 'A', 'നമുക്ക് ഇഷ്ടമുള്ള വിഭവങ്ങൾ പറയാൻ പറ്റുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെയും ഭക്ഷണക്രമം വ്യത്യാസപ്പെട്ടിരിക്കും.'), ('V', 'V', 'ആവശ്യമായ വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പിക്കുക.'), ('A', 'wide', 'ഞാൻ മെനു വിവരങ്ങൾ ഇപ്പോൾ തന്നെ ചോദിച്ചു നോക്കാം.')],
 'മെനു വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറി യാത്രയിൽ സ്പെഷ്യൽ ഫുഡ് ലഭിക്കുമോ? മെനുവിനെക്കുറിച്ചുള്ള വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Looking for special food on an anniversary trip? Ask about the menu in advance. Share this with your partner.',
 cap_mg='Anniversary trip-il special food kittumo? Menu details munkootti chodhichu manassilakkuka. Send this to your partner.')

