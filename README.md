# SpriteKit
SpriteKit is an abstraction of Wand--a set of ImageMagick bindings for Python--designed with the sole purpose of turning a sequence of (optionally) uniformly-sized images *(frames)* into a **sprite sheet.**

# API Info
SpriteKit is the culmination of two classes: the **Animation** and the **Sheet**, both of which inherit from Wand's **Image** class; any methods you can call on an Image can also be called on Animations and Sheets, but it's **probably not** in your best interest to call these methods on Animations.

Animations always end up within a Sheet at the end of the processing chain. This means any Image methods called on a Sheet are applied to the Animations added into it. Thus, processing an Animation before adding it to a sheet may lead to potentially unwanted results.

**TL;DR:** If you want to call **Image** methods on either of these classes, call them on the **Sheet** and **always do it last**. Alternatively, you may `clone` the respective Animation/Sheet instance down to an Image, sacrificing the abstractions SpriteKit provides in return.

# Requirements
- **python >= 3.14**
- **wand >= 0.6.12**

**Wand** requires **ImageMagick**. Installation instructions for your platform of choice can be found [in Wand's docs](https://docs.wand-py.org/en/0.6.12/guide/install.html).