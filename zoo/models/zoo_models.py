from odoo import models, fields, api

class ZooEnclosure(models.Model):
    _name = 'zoo.enclosure'
    _description = 'Zoo Enclosure'

    name = fields.Char(string='Name', required=True)
    type = fields.Selection([
        ('cage', 'Cage'),
        ('aquarium', 'Aquarium'),
        ('paddock', 'Paddock'),
        ('aviary', 'Aviary'),
        ('terrarium', 'Terrarium')
    ], string='Type', required=True)
    
    capacity = fields.Integer(string='Max Capacity', default=1)
    current_occupancy = fields.Integer(string='Current Occupancy', compute='_compute_occupancy')
    
    animal_ids = fields.One2many('zoo.animal', 'enclosure_id', string='Animals')
    responsible_id = fields.Many2one('res.users', string='Responsible Keeper')
    
    @api.depends('animal_ids')
    def _compute_occupancy(self):
        for record in self:
            record.current_occupancy = len(record.animal_ids)

class ZooAnimal(models.Model):
    _name = 'zoo.animal'
    _description = 'Zoo Animal'

    name = fields.Char(string='Name', required=True)
    species_id = fields.Many2one('zoo.species', string='Species', required=True)
    image = fields.Binary(string='Image')
    
    birth_date = fields.Date(string='Birth Date')
    age = fields.Integer(string='Age', compute='_compute_age')
    
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('unknown', 'Unknown')
    ], string='Gender', default='unknown')
    
    enclosure_id = fields.Many2one('zoo.enclosure', string='Enclosure')
    veterinarian_id = fields.Many2one('res.partner', string='Veterinarian', domain="[('is_company', '=', False)]")
    
    medical_history_ids = fields.One2many('zoo.medical.record', 'animal_id', string='Medical History')
    feeding_ids = fields.One2many('zoo.feeding.schedule', 'animal_id', string='Feeding Schedule')
    
    active = fields.Boolean(default=True)

    @api.depends('birth_date')
    def _compute_age(self):
        today = fields.Date.today()
        for record in self:
            if record.birth_date:
                record.age = today.year - record.birth_date.year - ((today.month, today.day) < (record.birth_date.month, record.birth_date.day))
            else:
                record.age = 0

class ZooSpecies(models.Model):
    _name = 'zoo.species'
    _description = 'Animal Species'

    name = fields.Char(string='Common Name', required=True)
    scientific_name = fields.Char(string='Scientific Name')
    diet_type = fields.Selection([
        ('herbivore', 'Herbivore'),
        ('carnivore', 'Carnivore'),
        ('omnivore', 'Omnivore')
    ], string='Diet Type')
    conservation_status = fields.Selection([
        ('lc', 'Least Concern'),
        ('nt', 'Near Threatened'),
        ('vu', 'Vulnerable'),
        ('en', 'Endangered'),
        ('cr', 'Critically Endangered')
    ], string='Conservation Status')

class ZooMedicalRecord(models.Model):
    _name = 'zoo.medical.record'
    _description = 'Animal Medical Record'
    _order = 'date desc'

    animal_id = fields.Many2one('zoo.animal', string='Animal', required=True)
    date = fields.Date(string='Date', default=fields.Date.today)
    type = fields.Selection([
        ('checkup', 'Routine Checkup'),
        ('vaccination', 'Vaccination'),
        ('injury', 'Injury'),
        ('surgery', 'Surgery')
    ], string='Type', required=True)
    description = fields.Text(string='Description', required=True)
    treatment = fields.Text(string='Treatment')

class ZooFeedingSchedule(models.Model):
    _name = 'zoo.feeding.schedule'
    _description = 'Animal Feeding Schedule'

    animal_id = fields.Many2one('zoo.animal', string='Animal', required=True)
    food_item = fields.Char(string='Food Item', required=True)
    quantity = fields.Float(string='Quantity (kg)')
    frequency = fields.Selection([
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('custom', 'Custom')
    ], string='Frequency', default='daily')
    time_of_day = fields.Char(string='Time of Day (e.g. 08:00)')
