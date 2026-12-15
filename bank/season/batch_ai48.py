# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd234', 'summer_holiday', 'A', 'office', 'ഗൾഫ് സ്കൂൾ ഹോളിഡേയ്സ്\nസമയത്ത് വരുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ഗൾഫിൽ അവധിയാകുമ്പോൾ നാട്ടിൽ വന്ന് ഹൗസ്ബോട്ടിൽ പോകണം.'), ('V', 'V', 'നേഹേ, ഏപ്രിൽ മെയ് മാസങ്ങളിൽ നല്ല തിരക്കായിരിക്കും, നേരത്തെ പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'ആ സമയത്ത് എസി കൂടുതൽ സമയം കിട്ടുമോ?'), ('V', 'wide', 'എസി വർക്ക് ചെയ്യുന്ന സമയം ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'എത്ര മണിക്കൂർ എസി കിട്ടുമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'അത് നല്ല കാര്യമാണ്, കുടുംബത്തോടൊപ്പം വരുമ്പോൾ അത് വേണമല്ലോ.')],
 'ഫാമിലി യാത്രയിൽ\nഎസി സമയം ചോദിക്കൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഗൾഫ് സ്കൂൾ അവധിക്ക് നാട്ടിൽ വരുമ്പോൾ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്കായി. എസി സമയം നേരത്തെ ചോദിക്കൂ. ഇത് പ്രവാസിയായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Visiting Alleppey during Gulf school holidays? Make sure to confirm the AC hours in writing before booking. Send this to a friend in Gulf.',
 cap_mg='Gulf school holidays samayathu naattil varunnavar ithu sradhikku. AC hours chodichu manassilaakku. Ithu Gulf-il ulla suhruthinu ayachu kodukku.')
