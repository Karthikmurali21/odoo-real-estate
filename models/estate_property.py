from odoo import fields, models
from datetime import date
from dateutil.relativedelta import relativedelta

def get_date(self):
    return date.today()+relativedelta(months=3)

class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Estate Property'

    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description')
    postcode = fields.Char(string='Postcode')
    date_availability = fields.Date(string='Date Availability', copy=False, default= get_date)
    expected_price = fields.Float(string='Expected Price', required=True)
    selling_price = fields.Float(string='Selling Price', readonly=True, copy=False)
    bedrooms = fields.Integer(string='Bedrooms')
    living_area = fields.Float(string='Living Area')
    facades = fields.Integer(string='Facades')
    garages = fields.Boolean(string='Garages')
    garden = fields.Boolean(string='garden')
    garden_area = fields.Integer(string='garden Area')
    garden_orientation = fields.Selection([('north', 'North'),('south', 'South'), ('east', 'East'),('west', 'West'),], string="Garden Orientation")
    state = fields.Selection([('New','new'),('Offer recieved','offer recieved'),('Sold','sold'),('Cancelled','cancelled'),], string='State', required=True, default='New', copy=False)
    active = fields.Boolean(string='Active', default=False)


