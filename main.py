from PIL import Image, ImageEnhance
import os

path = input("File/Filepath: ")

fn = os.path.splitext(os.path.basename(path))[0]

action = input("Action: ").capitalize()

if hasattr(ImageEnhance, action):
    func = getattr(ImageEnhance, action)
else:
    print("No Action with that name found")
    quit

amount = input("Amount: ")

im = Image.open(path)

enhancer = func(im)
im_enhanced = enhancer.enhance(float(amount))

save_folder = "res_images"
os.makedirs(save_folder,  exist_ok=True)

out_filename = f"{fn}_{action.lower()}_{amount}.png"
save_path = os.path.join(save_folder, out_filename)

im_enhanced.save(save_path)
print("Saved file at: " + save_path) 