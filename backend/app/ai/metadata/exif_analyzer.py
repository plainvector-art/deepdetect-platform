import os
from PIL import Image, ExifTags
from app.ai.base import BaseDetector
from app.ai.runtime import parse_json_array, resolve_binary, run_command

class EXIFDetector(BaseDetector):
    @property
    def name(self) -> str:
        return "EXIF & File Metadata Forensic Parser"

    async def analyze(self, file_path: str, **kwargs) -> dict:
        """
        Parses EXIF metadata and detects signs of software modification (e.g. Photoshop, GIMP).
        Returns metadata dict and editing suspicion score (0.0 to 1.0).
        """
        if not os.path.exists(file_path):
            return {"metadata_editing_score": 0.0, "error": "File not found"}

        editing_software_keywords = ["photoshop", "gimp", "lightroom", "canva", "picsart", "snapseed", "midjourney", "stable diffusion"]
        found_software = []
        has_exif = False
        exif_dict = {}

        try:
            exiftool = resolve_binary("EXIFTOOL_BIN", "exiftool")
            if exiftool:
                result = await run_command([exiftool, "-json", "-n", file_path], timeout=20)
                exif_dict = parse_json_array(result.get("stdout", ""))
                has_exif = bool(exif_dict)
                software_values = " ".join(
                    str(exif_dict.get(key, ""))
                    for key in ["Software", "ProcessingSoftware", "CreatorTool", "HistorySoftwareAgent"]
                ).lower()
                found_software = [kw for kw in editing_software_keywords if kw in software_values]
                score = 0.85 if found_software else 0.0
                if not has_exif:
                    score = 0.30
                return {
                    "metadata_editing_score": score,
                    "engine": "exiftool",
                    "has_exif": has_exif,
                    "detected_editing_software": found_software,
                    "camera_make": str(exif_dict.get("Make", "Unknown")),
                    "camera_model": str(exif_dict.get("Model", "Unknown")),
                    "software": str(exif_dict.get("Software", "Unknown")),
                    "date_taken": str(exif_dict.get("DateTimeOriginal", "Unknown")),
                    "raw_tags_count": len(exif_dict),
                }

            image = Image.open(file_path)
            raw_exif = image._getexif()

            if raw_exif:
                has_exif = True
                for tag_id, value in raw_exif.items():
                    tag_name = ExifTags.TAGS.get(tag_id, str(tag_id))
                    if isinstance(value, (str, int, float)):
                        exif_dict[tag_name] = str(value)
                        
                        # Check software tag
                        if tag_name.lower() in ["software", "processingsoftware", "imageuniqueid"]:
                            val_lower = str(value).lower()
                            for kw in editing_software_keywords:
                                if kw in val_lower and kw not in found_software:
                                    found_software.append(kw)

            # Score logic: If editing software found or EXIF completely stripped on high-res camera shot
            score = 0.0
            if found_software:
                score = 0.85
            elif not has_exif:
                score = 0.30  # Stripped EXIF is mildly suspicious for high-value media

            return {
                "metadata_editing_score": score,
                "engine": "pillow",
                "has_exif": has_exif,
                "detected_editing_software": found_software,
                "camera_make": exif_dict.get("Make", "Unknown"),
                "camera_model": exif_dict.get("Model", "Unknown"),
                "software": exif_dict.get("Software", "Unknown"),
                "date_taken": exif_dict.get("DateTimeOriginal", "Unknown")
            }
        except Exception as e:
            return {"metadata_editing_score": 0.0, "has_exif": False, "error": str(e)}
