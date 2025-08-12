class CsvFileValidator(object):
    def __init__(self, headers):
        self.headers = headers
    
    def __call__(self,file):

        # Extension check
        file_extension = os.path.splitext(file.name)[1]
        valid_extensions = [ ".csv", ".CSV"]
        
        if not file_extension.lower() in valid_extensions:
            msg = "Invalid file, select a valid CSV file"
            raise ValidationError("{}".format(msg), status='invalid')

        # File content check
        try:
            csv_format = csv.Sniffer().sniff(file.read(1024))
            file.seek(0,0)    
        except csv.Error:
            msg = "Invalid file, select a valid CSV file"
            raise ValidationError("{}".format(msg), status='invalid')
        
        csv_reader = csv.reader(file.read().splitlines(), dialect=csv_format,delimiter=";")

        for r_index, row in enumerate(csv_reader):

            # CSV headers check
            if r_index == 0:
                if sorted(self.headers) != sorted(row):
                    msg = "Missing or invalid headers"
                    raise ValidationError("{}".format(msg), status='invalid')   
     
            # Skip blank line
            if not "".join(str(field) for field in row):
                continue
        
        return True    
