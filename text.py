import os
import torch
from nodes import MAX_RESOLUTION
from .utils import FONTS_DIR
from ._offline_memory import check_allocation, checked_mul


class DrawText:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "text": ("STRING", {"multiline": True, "dynamicPrompts": True, "default": "Hello, World!"}),
                "font": (sorted([f for f in os.listdir(FONTS_DIR) if f.endswith(".ttf") or f.endswith(".otf")]),),
                "size": ("INT", {"default": 56, "min": 1, "max": 9999, "step": 1}),
                "color": ("STRING", {"multiline": False, "default": "#FFFFFF"}),
                "background_color": ("STRING", {"multiline": False, "default": "#00000000"}),
                "shadow_distance": ("INT", {"default": 0, "min": 0, "max": 100, "step": 1}),
                "shadow_blur": ("INT", {"default": 0, "min": 0, "max": 100, "step": 1}),
                "shadow_color": ("STRING", {"multiline": False, "default": "#000000"}),
                "horizontal_align": (["left", "center", "right"],),
                "vertical_align": (["top", "center", "bottom"],),
                "offset_x": ("INT", {"default": 0, "min": -MAX_RESOLUTION, "max": MAX_RESOLUTION, "step": 1}),
                "offset_y": ("INT", {"default": 0, "min": -MAX_RESOLUTION, "max": MAX_RESOLUTION, "step": 1}),
                "direction": (["ltr", "rtl"],),
            },
            "optional": {
                "img_composite": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("IMAGE", "MASK")
    FUNCTION = "execute"
    CATEGORY = "essentials/text"

    def execute(
        self,
        text,
        font,
        size,
        color,
        background_color,
        shadow_distance,
        shadow_blur,
        shadow_color,
        horizontal_align,
        vertical_align,
        offset_x,
        offset_y,
        direction,
        img_composite=None,
    ):
        from PIL import Image, ImageDraw, ImageFont, ImageColor, ImageFilter
        import torchvision.transforms.v2 as T

        pil_font = ImageFont.truetype(os.path.join(FONTS_DIR, font), size)

        lines = text.split("\n")
        if direction == "rtl":
            lines = [line[::-1] for line in lines]

        # Calculate text dimensions safely even for empty/whitespace strings
        text_width = max((pil_font.getbbox(line)[2] for line in lines), default=0)
        mask_bbox = pil_font.getmask(text).getbbox()
        if mask_bbox is not None:
            line_height = mask_bbox[3] + pil_font.getmetrics()[1]
        else:
            ascent, descent = pil_font.getmetrics()
            line_height = max(1, ascent + descent)
        text_height = max(1, line_height * max(1, len(lines)))
        text_width = max(1, text_width)

        if img_composite is not None:
            canvas_w = int(img_composite.shape[2])
            canvas_h = int(img_composite.shape[1])
        else:
            canvas_w = int(text_width + shadow_distance)
            canvas_h = int(text_height + shadow_distance)

        # Preflight RAM guard: RGBA PIL canvas(es) (4 B/px * up to 3) + float32 tensors (4*4 B/px * 2)
        pil_copies = 3 if (shadow_distance > 0 or img_composite is not None) else 1
        est_bytes = checked_mul(canvas_w, canvas_h, (pil_copies * 4) + (4 * 4 * 2))
        check_allocation(est_bytes, torch.device("cpu"), "DrawText+")

        if img_composite is not None:
            img_composite_pil = T.ToPILImage()(img_composite.permute([0, 3, 1, 2])[0].detach().cpu()).convert("RGBA")
            width = img_composite_pil.width
            height = img_composite_pil.height
            image = Image.new("RGBA", (width, height), color=background_color)
        else:
            img_composite_pil = None
            width = text_width
            height = text_height
            bg_rgb = ImageColor.getrgb(background_color)
            image = Image.new("RGBA", (canvas_w, canvas_h), color=bg_rgb)

        image_shadow = None
        if shadow_distance > 0:
            image_shadow = image.copy()

        for i, line in enumerate(lines):
            line_width = pil_font.getbbox(line)[2]
            if horizontal_align == "left":
                x = 0
            elif horizontal_align == "center":
                x = (width - line_width) / 2
            else:
                x = width - line_width

            if vertical_align == "top":
                y = 0
            elif vertical_align == "center":
                y = (height - text_height) / 2
            else:
                y = height - text_height

            x += offset_x
            y += i * line_height + offset_y

            draw = ImageDraw.Draw(image)
            draw.text((x, y), line, font=pil_font, fill=color)

            if image_shadow is not None:
                draw_shadow = ImageDraw.Draw(image_shadow)
                draw_shadow.text((x + shadow_distance, y + shadow_distance), line, font=pil_font, fill=shadow_color)

        if image_shadow is not None:
            image_shadow = image_shadow.filter(ImageFilter.GaussianBlur(shadow_blur))
            image = Image.alpha_composite(image_shadow, image)

        mask = T.ToTensor()(image).unsqueeze(0).permute([0, 2, 3, 1])
        mask = mask[:, :, :, 3] if mask.shape[3] == 4 else torch.ones_like(mask[:, :, :, 0])

        if img_composite_pil is not None:
            image = Image.alpha_composite(img_composite_pil, image)

        image = T.ToTensor()(image).unsqueeze(0).permute([0, 2, 3, 1])

        return (image[:, :, :, :3], mask)


TEXT_CLASS_MAPPINGS = {
    "DrawText+": DrawText,
}

TEXT_NAME_MAPPINGS = {
    "DrawText+": "🔧 Draw Text",
}
