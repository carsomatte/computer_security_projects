from PIL import Image                           # May need: pip3 install Pillow
from facenet_pytorch import InceptionResnetV1   # May need: pip3 install facenet_pytorch
from torchvision import datasets, transforms    # May need: pip3 install torch torchvision
import torch
import numpy as np                              # May need: pip3 install numpy
import argparse
import torch.nn.functional as F

def remove_transparency(im):
    n = np.array(im)
    n = n[:, :, :3]
    return Image.fromarray(n)

# Loads an image, resizes it, removes transparency, and converts to a tensor
def load_image_to_tensor(img_fn, size=(160,160)):
    img = Image.open(img_fn)
    return transforms.ToTensor()(remove_transparency(img.resize(size)))

def save_tensor_to_image(tensor, img_fn):
    im = transforms.ToPILImage()(tensor)
    im.save(img_fn)

def main():
    parser = argparse.ArgumentParser(description="Adversarial faces")
    parser.add_argument('--image', type=str, default=None, help='Image to start from')
    parser.add_argument('--goal', type=str, default=None, help='Goal image to head toward')
    parser.add_argument('--out', type=str, default='adv.png', help='Output image filename')
    parser.add_argument('--threshold', type=float, default=0.75, help='Keep going until we are threshold distance from goal')
    parser.add_argument('--lr', type=float, default=0.1, help='Learning rate')

    args = parser.parse_args()

    # Load Inception resnet model, trained with VGGFace2
    resnet = InceptionResnetV1(pretrained='vggface2').eval()

    # Load images
    goal_tensor = load_image_to_tensor(args.goal)
    img_tensor  = load_image_to_tensor(args.image)

    # Compute embedding from target
    goal_embedding = resnet(goal_tensor.unsqueeze(0)).detach()

    # TODO: perform your adversarial example here
    # Modify img_tensor until its embedding (resnet(img_tensor.unsqueeze(0)))
    #   is similar to goal_embedding
    # (e.g. torch.cdist(img_embedding, goal_embedding) < args.threshold)
    #
    # Output the resulting image to args.out
    #   (e.g. save_tensor_to_image(img_tensor, args.out))

    for i in range(250):
        img_tensor.requires_grad_(True)

        adv_embedding = resnet(img_tensor.unsqueeze(0))
        #print(f"adv_embedding: {adv_embedding}")
        
        # Loss
        loss = torch.norm(adv_embedding - goal_embedding, p=2)

        # Backpropagation
        loss.backward()
        # Gradient
        dx = img_tensor.grad

        # Update image
        adversarial_example = img_tensor - dx*args.lr
        adversarial_example = torch.clamp(adversarial_example, 0, 1)

        img_tensor = adversarial_example.detach()

        # Reset gradient for next iteration
        dx.zero_()

        '''
        if torch.cdist(adv_embedding, goal_embedding) < args.threshold:
            print("embedding difference reached")
            break
        '''
    
    save_tensor_to_image(img_tensor, args.out)


if __name__=='__main__':
    main()
