from flask import Blueprint, abort , make_response
from app.models.cat import cats

cats_bp = Blueprint("cat_bp",__name__, url_prefix="/cats")

@cats_bp.get("")
def get_all_cats():
    result_list = [
        {
            "id": cat.id,
            "name": cat.name,
            "color": cat.color,
            "personality": cat.personality
        }
        for cat in cats
    ]
    return result_list

@cats_bp.get("/<id>")
def get_one_cat(id):
    cat = validate_cat(id)

    return {
        "id": cat.id,
        "name": cat.name,
        "color": cat.color,
        "personality": cat.personality
    }

def validate_cat(id):
    try:
        cat_index = int(id)
    except ValueError:
        invalid = {"message": f"Cat id {id} must by a number"}

        abort(make_response(invalid,400))

    for cat in cats:
        if cat.id == id:
            return cat
        
    not_found = {"message":f"cat id {id} not found in current cat selection."}
    abort(make_response(not_found,404))
    

    
