# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd229', 'festival_seeker', 'A', 'canal', 'ഓണം സമയത്ത് ഹൗസ്ബോട്ട്\nയാത്രയിൽ അറിയേണ്ടത്', [('A', 'wide', 'സുനിലേ, ഓണത്തിന് ഹൗസ്ബോട്ട് പോകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'പ്രിയേ, ഓണം സീസണിൽ കായലിൽ വള്ളംകളികളും തിരക്കും കൂടുതലായിരിക്കും.'), ('A', 'A', 'അപ്പോൾ സാധാരണ പോകുന്ന റൂട്ടിൽ മാറ്റം വരുമോ?'), ('V', 'wide', 'സാധ്യതയുണ്ട്. ചിലപ്പോൾ റൂട്ടോ അല്ലെങ്കിൽ ക്രൂസിങ് സമയമോ മാറിയേക്കാം.'), ('V', 'V', 'അതുകൊണ്ട് ബുക്കിംഗിന് മുൻപ് തന്നെ അന്ന് പോകുന്ന റൂട്ട് ഏതൊക്കെയെന്ന് ചോദിക്കണം.'), ('A', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ചാൽ മതിയല്ലോ. വള്ളംകളി കാണാൻ പറ്റുമോ എന്നും ചോദിക്കാം.')],
 'ഓണം യാത്രകൾക്ക്\nറൂട്ട് ചോദിക്കാം', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം സീസണിൽ ആലപ്പുഴയിൽ വരുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. തിരക്ക് കാരണം റൂട്ടുകളിൽ മാറ്റം വന്നേക്കാം. എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. സീസൺ വിവരങ്ങൾക്കായി കമന്റ് ചെയ്യൂ.',
 cap_en='Visiting Alleppey during the Onam season? Routes and timings might change due to the rush. Always get your trip details confirmed on WhatsApp. Ask us how.',
 cap_mg='Onam samayathu Alleppey varunnavar ithu sradhikkuka. Routes maran sadhyathayundu. Ella karyangalum WhatsApp-il chodichu manassilaakkuka. Enthanu ningalude thirumanam?')
