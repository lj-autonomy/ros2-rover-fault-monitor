from setuptools import find_packages, setup

package_name = 'rover_autonomy'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Rover Engineer',
    maintainer_email='engineer@nasa.gov',
    description='Autonomous Mars Rover Fault Protection System',
    license='MiT',
    entry_points={
        'console_scripts': [
            'rover_sensors = rover_autonomy.rover_sensors:main',
            'fault_monitor = rover_autonomy.fault_monitor:main',
        ],
    },
)
