from pydantic import BaseModel, Field, ConfigDict

from tools.fakers import fake_ru


class ExerciseSchema(BaseModel):
    """
    Описание структуры задания.
    """
    model_config = ConfigDict(populate_by_name=True)

    id: str
    title: str
    course_id: str = Field(alias="courseId")
    max_score: int = Field(alias="maxScore")
    min_score: int = Field(alias="minScore")
    order_index: int = Field(alias="orderIndex")
    description: str
    estimated_time: str = Field(alias="estimatedTime")


class GetExerciseResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение задания..
    """
    exercise: ExerciseSchema


class GetExercisesQuerySchema(BaseModel):
    """
    Описание структуры запроса на получение списка заданий.
    """
    model_config = ConfigDict(populate_by_name=True)

    course_id: str = Field(alias="courseId")


class GetExercisesResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение списка заданий.
    """
    exercises: list[ExerciseSchema]


class CreateExerciseRequestSchema(BaseModel):
    """
    Описание структуры запроса на создание задания.
    """
    model_config = ConfigDict(populate_by_name=True)

    # Добавили генерацию случайного заголовка
    title: str = Field(default_factory=fake_ru.sentence)
    # Добавили генерацию случайного course_id
    course_id: str = Field(alias="courseId", default_factory=fake_ru.uuid4)
    # Добавили генерацию случайного максимального балла
    max_score: int = Field(alias="maxScore", default_factory=fake_ru.max_score)
    # Добавили генерацию случайного минимального балла
    min_score: int = Field(alias="minScore", default_factory=fake_ru.min_score)
    # Добавили генерацию случайного order_index
    order_index: int = Field(alias="orderIndex", default_factory=lambda: fake_ru.integer(1, 10))
    description: str = Field(alias="description", default_factory=fake_ru.sentence)
    # Добавили генерацию случайного описания
    description: str = Field(default_factory=fake_ru.text)
    # Добавили генерацию случайного предполагаемого времени прохождения курса
    estimated_time: str = Field(alias="estimatedTime", default_factory=fake_ru.estimated_time)


class CreateExerciseResponseSchema(BaseModel):
    """
    Описание структуры ответа создания задания.
    """
    exercise: ExerciseSchema


class UpdateExerciseRequestSchema(BaseModel):
    """
    Описание структуры запроса на обновление задания.
    """
    model_config = ConfigDict(populate_by_name=True)

    title: str | None = Field(default_factory=fake_ru.sentence)
    course_id: str | None = Field(alias="courseId", default_factory=fake_ru.uuid4)
    max_score: int | None = Field(alias="maxScore", default_factory=fake_ru.max_score)
    min_score: int | None = Field(alias="minScore", default_factory=fake_ru.min_score)
    order_index: int | None = Field(alias="orderIndex", default_factory=lambda: fake_ru.integer(1, 10))
    description: str | None = Field(default_factory=fake_ru.text)
    estimated_time: str | None = Field(alias="estimatedTime", default_factory=fake_ru.estimated_time)


class UpdateExerciseResponseSchema(BaseModel):
    """
    Описание структуры ответа обновления задания.
    """
    exercise: ExerciseSchema


create_request = CreateExerciseRequestSchema()
update_request = UpdateExerciseRequestSchema()
