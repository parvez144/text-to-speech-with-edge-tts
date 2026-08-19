import asyncio
import edge_tts
import os

# যে টেক্সটটি অডিওতে রূপান্তর করতে চান
text = "সবাইকে মনোযোগ দেওয়ার জন্য অনুরোধ করা হচ্ছে। এখন আমাদের দুপুরের খাবার ও বিশ্রামের বিরতি শুরু হচ্ছে। বিরতি শেষ হবে ঠিক এক ঘণ্টা পর। সবাইকে সময়মতো পুনরায় কাজে যোগদানের জন্য অনুরোধ করা হচ্ছে। ধন্যবাদ।"

# উন্নতমানের বাংলা ভয়েস (Microsoft Azure Neural Voices)
# অন্যান্য অপশন: 
# "bn-BD-PradeepNeural" (বাংলাদেশি পুরুষ কণ্ঠ)
# "bn-IN-TanishaaNeural" (ভারতীয় নারী কণ্ঠ)
# "bn-IN-BashkarNeural" (ভারতীয় পুরুষ কণ্ঠ)
voice = "bn-IN-TanishaaNeural"

output_file = "output.mp3"

async def main():
    print("উন্নতমানের অডিও তৈরি হচ্ছে, দয়া করে অপেক্ষা করুন...")
    
    # edge-tts ব্যবহার করে অডিও তৈরি
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)
    
    print(f"অডিও সফলভাবে তৈরি হয়েছে এবং '{output_file}' নামে সেভ করা হয়েছে!")
    
    # Windows-এ সরাসরি ফাইলটি প্লে করার জন্য
    if os.name == 'nt':
        os.startfile(output_file)

if __name__ == "__main__":
    asyncio.run(main())