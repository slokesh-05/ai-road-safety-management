from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField, FileRequired
from wtforms import SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length


class ComplaintForm(FlaskForm):
    title = StringField("Complaint Title", validators=[DataRequired(), Length(max=160)])
    description = TextAreaField("Description", validators=[DataRequired(), Length(min=20, max=2000)])
    road_type = SelectField(
        "Road Type",
        choices=[
            ("residential", "Residential"),
            ("urban_arterial", "Urban Arterial"),
            ("highway", "Highway"),
            ("rural", "Rural"),
        ],
        validators=[DataRequired()],
    )
    damage_type = SelectField(
        "Damage Type",
        choices=[
            ("pothole", "Pothole"),
            ("longitudinal_crack", "Longitudinal Crack"),
            ("transverse_crack", "Transverse Crack"),
            ("alligator_crack", "Alligator Crack"),
        ],
        validators=[DataRequired()],
    )
    latitude = StringField("Latitude", validators=[DataRequired(), Length(max=20)])
    longitude = StringField("Longitude", validators=[DataRequired(), Length(max=20)])
    landmark = StringField("Landmark", validators=[Length(max=180)])
    address_text = StringField("Address", validators=[Length(max=255)])
    image = FileField(
        "Road Image",
        validators=[
            FileRequired(),
            FileAllowed(["jpg", "jpeg", "png", "webp"], "Upload a road image."),
        ],
    )
    submit = SubmitField("Submit complaint")
