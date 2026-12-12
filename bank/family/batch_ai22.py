# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt104', 'elders_trip', 'A', 'houseboat', '3 കാര്യം:\nമുതിർന്നവരുടെ യാത്രയ്ക്ക്\nശ്രദ്ധിക്കുക!', [('A', 'wide', 'ബൈജൂ, ബാത്ത്റൂം സൗകര്യം പ്രായമായവർക്ക് എളുപ്പമാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, നടക്കാനുള്ള ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാൻ എന്ത് ചെയ്യാം?'), ('A', 'A', 'മുൻകൂട്ടി ആ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ വാങ്ങുക.')],
 'മുതിർന്നവരുടെ സുഖയാത്രയ്ക്ക്\nഇവ മുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='മുതിർന്നവരുമായി യാത്ര ചെയ്യുമ്പോൾ ബാത്ത്റൂം സൗകര്യവും നടക്കാനുള്ള ബുദ്ധിമുട്ടുകളും മുൻകൂട്ടി ചോദിക്കണം. ഈ കുടുംബ യാത്ര തുടങ്ങുന്ന അനിയന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Check bathroom and walking facilities for elders in advance. Send this video to your brother who is planning a family trip.',
 cap_mg='MutHirnnavarumayi yatra cheyyumbol bathroom soukaryavum nadakkannulla budhimuttukalum munkootti chodikkanam. Ee kutumba yatra thudangunna aniyanu ee video ayachu kodukkoo.')

