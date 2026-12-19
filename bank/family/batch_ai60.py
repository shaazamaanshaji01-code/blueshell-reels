# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd261', 'kids_small', 'B', 'kitchen', 'കുട്ടികൾക്ക് സ്പൈസി ഭക്ഷണം ആണോ?', [('A', 'wide', 'രാജേഷേ, കുട്ടികൾക്ക് സ്പൈസി ഭക്ഷണം ആണോ?'), ('V', 'V', 'ബിന്ദൂ, കുട്ടികൾക്കായുള്ള ഭക്ഷണം മുൻകൂട്ടി പറയാൻ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'എരിവില്ലാത്ത ഭക്ഷണം ലഭിക്കുമോ?'), ('V', 'wide', 'മെനു ഓരോ ബോട്ടിലും ദിവസവും മാറാം.'), ('V', 'V', 'കുട്ടികളുടെ ഭക്ഷണക്രമം വാട്സാപ്പിൽ ചോദിച്ചുറപ്പിക്കുക.'), ('A', 'wide', 'ഞാൻ മെനുവിന്റെ കാര്യം ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'കുട്ടികളുടെ ഭക്ഷണത്തിനായി\nമെനു മുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='കുട്ടികളുമായി ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ എരിവില്ലാത്ത ഭക്ഷണം കിട്ടാൻ മെനു മുൻകൂട്ടി ചോദിച്ചറിയുക. കുടുംബത്തോടൊപ്പം യാത്ര ചെയ്യുന്നവർക്ക് ഇത് ഉപകാരപ്പെടും.',
 cap_en='Check the menu in advance to ensure mild food for kids on a houseboat trip. Helpful for families traveling together.',
 cap_mg='Kuttikalumayi houseboat-il pokumbol mild food kittan menu munkutti chodichariyuka. Family-ku travel cheyyunnavarkku ithu upayogappedum.')
