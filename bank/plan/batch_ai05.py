# plan: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld018', 'out_of_state', 'B', 'hotellobby', 'പുറത്തുനിന്ന് വരുമ്പോൾ\nഒരു തെറ്റായ കാഴ്ചപ്പാട്.\nഇത് ശരിയല്ല.', [('A', 'wide', 'ജെയ്സൺ, ആലപ്പുഴയിൽ എല്ലാ ബോട്ടുകളും ഒരേപോലെ അല്ല.'), ('V', 'V', 'നീതൂ, ചെക്ക് ഇൻ സമയം, എസി ആവശ്യകത ഓരോന്നും വ്യത്യസ്തമാണ്.'), ('A', 'A', 'വാട്സ്ആപ്പിൽ എഴുതി ക്ലിയർ ആക്കി വെക്കൂ.'), ('V', 'wide', 'മലിണ്ടാതിരിക്കാൻ എല്ലാം ഡോക്യുമെന്റ് ചെയ്യൂ.')],
 'എല്ലാം എഴുതി\nക്ലിയർ ആക്കൂ.', topics.CTAS['plan'][0], theme='crm',
 cap_ml='ആലപ്പുഴയിലെ ബോട്ടുകളിൽ ചെക്ക് ഇൻ സമയം, എസി സമയം എന്നിവ വ്യത്യസ്തമാണ്. വാട്സ്ആപ്പിൽ എഴുതി ക്ലിയർ ആക്കി വെക്കുന്നത് നല്ലതാണ്. മലിണ്ടാതിരിക്കാൻ ശ്രദ്ധിക്കൂ.',
 cap_en='Check-in and AC times vary across boats in Alappuzha. It is good to clarify everything in writing on WhatsApp. Be careful to avoid misunderstandings.',
 cap_mg='Alappuzhile boatukkalil check-in time, AC time ennu vivyastam. WhatsApp il ezhuthi clear aakki vekkunnathu nallaadha. Malindathirikaana shraddikkoo.')

duo('plt019', 'out_of_state', 'A', 'jetty', '3 കാര്യം:\nയാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ\nഇത് മറക്കരുത്.', [('A', 'wide', 'അജ്മലേ, ഒന്ന്: ബോട്ടിന്റെ ചെക്ക് ഇൻ സമയം എഴുതി വാങ്ങൂ.'), ('V', 'V', 'ഫാത്തിമാ, രണ്ട്: ആകെ യാത്രാ സമയം വ്യക്തമാക്കൂ.'), ('A', 'A', 'മൂന്ന്: എസി സമയം, മുറികളുടെ എണ്ണം ചോദിക്കൂ.'), ('V', 'wide', 'ഈ മൂന്നും വാട്സ്ആപ്പിൽ എഴുതി വെക്കൂ.')],
 'എല്ലാം എഴുതി\nവെക്കുന്നത് സുരക്ഷിതം.', topics.CTAS['plan'][0], theme='tip',
 cap_ml='യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ചെക്ക് ഇൻ സമയം, യാത്രാ ദൈർഘ്യം, എസി സമയം എന്നിവ എഴുതി വാങ്ങണം. വാട്സ്ആപ്പിൽ ക്ലിയർ ആക്കുന്നത് നല്ലതാണ്. നിങ്ങൾക്കെന്താണ് മുൻഗണന?',
 cap_en='When planning a trip, get check-in time, duration, and AC hours in writing. Clarifying on WhatsApp is good. What is your priority?',
 cap_mg='Yaara plan cheyyumba check-in time, duration, AC hours ennich ezhuthi vangannam. WhatsApp-il clear aakkunnathu nallaadha. Ningalku enthan munaganana?')

