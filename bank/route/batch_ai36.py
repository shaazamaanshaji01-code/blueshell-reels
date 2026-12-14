# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd154', 'village_life', 'A', 'veranda', 'കുട്ടനാട്: കടലിനേക്കാൾ താഴ്ന്ന പാടങ്ങൾ', [('A', 'wide', 'ബാലാ, കുട്ടനാട്ടിലെ പാടങ്ങൾ കാണാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, എല്ലാ ബോട്ടും ഒരേ വഴിയിലൂടെയാണോ പോകുന്നത്?'), ('A', 'A', 'ജലനിരപ്പും സീസണും റൂട്ടിനെ മാറ്റാം.'), ('V', 'wide', 'ഏത് പ്രദേശങ്ങൾ കാണുമെന്ന് ചോദിക്കുക.')],
 'റൂട്ട് മാറാം\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='കടലിനേക്കാൾ താഴ്ന്ന പാടങ്ങൾ കാണാൻ എന്ത് ചെയ്യണം? റൂട്ട് ഫിക്സ്ഡ് അല്ലെന്നും ജലനിരപ്പിന് അനുസരിച്ച് മാറുമെന്നും അറിയുക. പ്രധാന സ്ഥലങ്ങൾ ഏതൊക്കെ എന്ന് മുൻകൂട്ടി ചോദിക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Want to see fields lying below sea level? Remember that routes are not fixed and can change based on water levels. Ask in advance which areas are covered. Share this with your friends.',
 cap_mg='Kadalinekkaal thaazhna paadangal kaanumo? Route fixed alla ennum jalanirappinu anusarichu maarum ennum ariyanam. Pradhaana sthalangal ethethu ennu munkootti chodikkuka. Ithu mattullavarakku ayachu kodukku.')
